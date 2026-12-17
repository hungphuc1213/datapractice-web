# Strings, NULLs & Casting

Data typed by people is rarely clean: extra spaces, mixed case, numbers stored as text, empty boxes. This lesson gathers the tools to handle text, missing values and data types inside a SQL query.

Example table `leads`:

| lead_id | full_name | email | phone | budget |
|---|---|---|---|---|
| 1 | `  nguyen an ` | ` AN5@GMAIL.COM` | `+84 912 345 678` | `1,500,000` |
| 2 | `TRAN binh` | NULL | `0987 654 321` | `' '` |
| 3 | `Le Chi` | `chi@lydemo.edu.vn` | NULL | NULL |

## 1. NULL: an unknown value

- Any calculation with NULL gives NULL: `5 + NULL`, `'a' || NULL`.
- A comparison with NULL is never true: use `IS NULL` / `IS NOT NULL`.
- Aggregates (`SUM`, `AVG`, `COUNT(col)`) **skip** NULL; `COUNT(*)` counts every row.

## 2. COALESCE and NULLIF

```sql
COALESCE(email, phone, 'no contact')   -- first value that is not NULL
NULLIF(TRIM(email), '')                -- blank text → NULL
```

They often work together: `NULLIF` turns a "fake" value (blank text, zero) into NULL, then `COALESCE` picks the fallback.

**Safe division**: `NULLIF(denominator, 0)` makes a division by zero return NULL instead of an error.

```sql
SELECT signups * 100.0 / NULLIF(clicks, 0) AS signup_rate FROM campaigns;
```

When the statement says "NULL when there are no clicks", do not replace it with 0: 0% means "clicks but nobody signed up", which is not the same as "cannot be measured".

## 3. Cleaning text

| Function | Example | Result |
|---|---|---|
| `TRIM(s)` | `TRIM('  nguyen an ')` | `nguyen an` |
| `LOWER(s)` / `UPPER(s)` | `LOWER(' AN5@GMAIL.COM')` | ` an5@gmail.com` |
| `INITCAP(s)` | `INITCAP('TRAN binh')` | `Tran Binh` |
| `LENGTH(s)` | `LENGTH('Le Chi')` | 6 |
| `REPLACE(s, a, b)` | `REPLACE('1,500,000', ',', '')` | `1500000` |
| `SPLIT_PART(s, sep, n)` | `SPLIT_PART('chi@lydemo.edu.vn', '@', 2)` | `lydemo.edu.vn` |
| `SUBSTRING(s FROM i FOR n)` | `SUBSTRING('0912345678' FROM 1 FOR 4)` | `0912` |

The usual order: `LOWER(TRIM(col))` before comparing or grouping, so `Gmail.com` and `gmail.com ` end up in the same group.

## 4. Pattern search: LIKE and ILIKE

```sql
WHERE full_name ILIKE '%nguyen%'   -- contains "nguyen", any letter case
  AND source    ILIKE 'facebook%'  -- starts with "facebook"
```

`%` matches any text, `_` exactly one character. `LIKE` is case-sensitive; `ILIKE` (PostgreSQL) is not.

## 5. Joining text: ||, CONCAT, CONCAT_WS

| Written as | Result when city is NULL |
|---|---|
| `name \|\| ' - ' \|\| city` | NULL |
| `CONCAT(name, ' - ', city)` | `Le Chi - ` |
| `CONCAT_WS(' - ', name, city)` | `Le Chi` |

`CONCAT_WS` (with separator) only puts the separator between pieces that are not NULL, the safe choice for labels and addresses.

## 6. Regular expressions: REGEXP_REPLACE

```sql
REGEXP_REPLACE('+84 912 345 678', '[^0-9]', '', 'g')   -- '84912345678'
```

`[^0-9]` = any character that is not a digit; the `'g'` flag replaces every match. Then normalise the prefix: `CASE WHEN d LIKE '84%' THEN '0' || SUBSTRING(d FROM 3) ELSE d END`. Do not use `REPLACE(d, '84', '0')`: it also replaces an "84" in the middle of the number.

## 7. Casting: CAST and ::

```sql
CAST('1500000' AS NUMERIC)     -- 1500000
'2026-03-15'::date             -- DATE
NULLIF(REPLACE(TRIM(budget), ',', ''), '')::numeric
```

Casting an empty string `''` to a number is an **error**, so clean and `NULLIF` before casting. Cast one side of a division to `numeric` to avoid integer division.

## 8. Rounding

| Function | 2.17 | -2.17 |
|---|---|---|
| `ROUND(x, 1)` | 2.2 | -2.2 |
| `CEIL(x)` | 3 | -2 |
| `FLOOR(x)` | 2 | -3 |
| `TRUNC(x)` | 2 | -2 |

Boxes needed = `CEIL(items / capacity)`. Round up to a half: `CEIL(x * 2) / 2`.

## Checklist

- Clean (`TRIM`, `LOWER`) before comparing or grouping.
- Blank text → NULL with `NULLIF` before casting or COALESCE.
- Divide with `NULLIF(denominator, 0)` and `100.0`.
- Build labels that may miss a piece with `CONCAT_WS`.
- Pick the right rounding: ROUND, CEIL or FLOOR.
