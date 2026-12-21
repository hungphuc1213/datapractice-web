# Data Cleaning in SQL

Real data is messy: the same guest typed three ways, statuses in mixed case, rates stored as text like `"$1,200"`, duplicated bookings, dates in several formats. Analysts spend a large part of their time here, because **wrong cleaning gives wrong numbers that look right**.

Example table `bookings` (raw):

| booking_id | guest_name | nationality | status | nightly_rate | check_in |
|---|---|---|---|---|---|
| 1 | " nguyen an" | VN | Confirmed | "$120" | 2026-03-01 |
| 2 | "Nguyen An" | Vietnam | confirmed | "120.00" | 01/03/2026 |
| 3 | NULL | viet nam | CANCELLED | "" | 2026-03-05 |
| 4 | "Tran Binh" | US | confirmed | "1,050" | 2026-03-07 |
| 4 | "Tran Binh" | US | confirmed | "1,050" | 2026-03-07 |

## 1. Profile first

Before fixing anything, measure the problems:

```sql
SELECT COUNT(*)                              AS rows,
       COUNT(DISTINCT booking_id)            AS unique_ids,       -- 4 < 5: duplicates
       COUNT(*) - COUNT(guest_name)          AS missing_names,
       COUNT(*) FILTER (WHERE TRIM(nightly_rate) = '') AS blank_rates,
       COUNT(DISTINCT status)                AS status_variants  -- 3 spellings
FROM bookings;
```

A quick `SELECT status, COUNT(*) FROM bookings GROUP BY status` shows every spelling you must handle.

## 2. Text: trim, case, spaces

```sql
SELECT INITCAP(TRIM(REGEXP_REPLACE(guest_name, '\s+', ' ', 'g'))) AS guest_name,
       LOWER(TRIM(status)) AS status
FROM bookings;
```

- `REGEXP_REPLACE(…, '\s+', ' ', 'g')` collapses every run of whitespace (tabs and line breaks included) into one space; `TRIM` then removes the leading/trailing space. `TRIM` alone removes only spaces, not tabs, so it goes last.
- Normalize case **before** comparing or grouping: `LOWER(TRIM(x))`.
- Empty string is not NULL: `NULLIF(TRIM(x), '')` turns blanks into NULL so that `COUNT` and `COALESCE` treat them as missing.

## 3. Mapping variants to one value

![Mapping spelling variants to one value](/lessons/data-cleaning/map-variants.svg)

```sql
SELECT CASE
         WHEN LOWER(TRIM(nationality)) IN ('vn', 'vietnam', 'viet nam') THEN 'VN'
         WHEN LOWER(TRIM(nationality)) IN ('us', 'usa', 'united states') THEN 'US'
         ELSE UPPER(TRIM(nationality))
       END AS nationality
FROM bookings;
```

With many variants, a small mapping table (or `VALUES` list) joined on the cleaned key is easier to maintain:

```sql
WITH map(raw, code) AS (VALUES ('vn','VN'), ('vietnam','VN'), ('viet nam','VN'), ('us','US'))
SELECT b.booking_id, COALESCE(m.code, UPPER(TRIM(b.nationality))) AS nationality
FROM bookings b
LEFT JOIN map m ON m.raw = LOWER(TRIM(b.nationality));
```

## 4. Numbers stored as text

```sql
SELECT booking_id,
       NULLIF(REGEXP_REPLACE(nightly_rate, '[^0-9.]', '', 'g'), '')::numeric AS nightly_rate
FROM bookings;
```

`'$120'` → `120`, `'1,050'` → `1050`, `''` → NULL. Remove everything that is not a digit or a dot, turn the empty result into NULL, then cast. Check the statement for the decimal separator: in some files `1.050` means one thousand fifty.

## 5. Missing values

- `COALESCE(guest_name, 'Unknown')`: replace NULL by a constant.
- Fill from another row of the same entity, for example the most common name of the same guest_id:

```sql
SELECT b.booking_id,
       COALESCE(b.guest_name, g.best_name) AS guest_name
FROM bookings b
LEFT JOIN (
  SELECT guest_id, MODE() WITHIN GROUP (ORDER BY guest_name) AS best_name
  FROM bookings WHERE guest_name IS NOT NULL GROUP BY guest_id
) g USING (guest_id);
```

Decide deliberately: drop the row, fill a default, or fill from related data. The statement tells you which.

## 6. Duplicates

**Exact duplicates** (every column equal):

```sql
SELECT DISTINCT * FROM bookings;                      -- remove them
SELECT booking_id, COUNT(*) FROM bookings
GROUP BY booking_id, guest_name, nationality, status, nightly_rate, check_in
HAVING COUNT(*) > 1;                                  -- list them
```

**Keep one row per key** (latest, first, best): `ROW_NUMBER` is the standard tool.

```sql
WITH ranked AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY guest_id ORDER BY check_in, booking_id) AS rn
  FROM bookings
)
SELECT * FROM ranked WHERE rn = 1;   -- first booking per guest
```

Always add a tie-break column (here booking_id) so the result is deterministic.

## 7. Dates in mixed formats

```sql
SELECT booking_id,
       CASE
         WHEN check_in ~ '^\d{4}-\d{2}-\d{2}$' THEN TO_DATE(check_in, 'YYYY-MM-DD')
         WHEN check_in ~ '^\d{2}/\d{2}/\d{4}$' THEN TO_DATE(check_in, 'DD/MM/YYYY')
       END AS check_in_date
FROM bookings;
```

`~` is a regular-expression match in PostgreSQL. Test the pattern before converting, otherwise one bad value makes the whole cast fail. Is `01/03` March 1st or January 3rd? The statement must say; never guess.

## 8. Build the pipeline with CTEs

![A cleaning pipeline built from CTEs](/lessons/data-cleaning/cleaning-pipeline.svg)

```sql
WITH cleaned AS (
  SELECT DISTINCT
         booking_id,
         INITCAP(TRIM(guest_name)) AS guest_name,
         LOWER(TRIM(status))       AS status,
         NULLIF(REGEXP_REPLACE(nightly_rate, '[^0-9.]', '', 'g'), '')::numeric AS nightly_rate
  FROM bookings
)
SELECT status, COUNT(*) AS bookings, ROUND(AVG(nightly_rate), 2) AS avg_rate
FROM cleaned
GROUP BY status;
```

One CTE per cleaning step keeps each transformation testable.

## Checklist

- Profiled the column (`GROUP BY col`) to see every variant?
- TRIM + LOWER before comparing; blanks turned into NULL with NULLIF?
- Text numbers stripped and cast; separators as the statement defines?
- Duplicates: exact (DISTINCT) or per key (ROW_NUMBER with a tie-break)?
- Mixed dates converted by pattern, not by guessing?
