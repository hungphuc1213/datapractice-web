# Aggregation & Built-in Functions

Raw rows rarely answer a business question; summaries do. This lesson covers aggregate functions, `GROUP BY` / `HAVING`, conditional logic with `CASE`, and the built-in text, number and date functions you need to turn messy columns into clean metrics.

Example table `trips`:

| trip_id | city | tier | fare | distance_km | status | started_at |
|---|---|---|---|---|---|---|
| 1 | Hanoi | car | 120 | 8.2 | completed | 2026-03-01 08:10 |
| 2 | Hanoi | bike | 35 | 3.1 | completed | 2026-03-01 09:00 |
| 3 | HCMC | car | NULL | 12.0 | cancelled | 2026-03-02 18:30 |
| 4 | HCMC | car | 150 | 10.5 | completed | 2026-03-03 07:45 |
| 5 | HCMC | bike | 40 | 4.0 | completed | 2026-03-03 21:15 |

## 1. Aggregate functions

| Function | Returns | NULL handling |
|---|---|---|
| `COUNT(*)` | number of rows | counts every row |
| `COUNT(col)` | rows where col is not NULL | skips NULL |
| `COUNT(DISTINCT col)` | unique non-NULL values | skips NULL |
| `SUM`, `AVG`, `MIN`, `MAX` | total, mean, smallest, largest | skip NULL |

```sql
SELECT COUNT(*)          AS trips,        -- 5
       COUNT(fare)       AS paid_trips,   -- 4 (trip 3 has NULL fare)
       SUM(fare)         AS revenue,      -- 345
       AVG(fare)         AS avg_fare,     -- 86.25 = 345 / 4, not / 5!
       COUNT(DISTINCT city) AS cities     -- 2
FROM trips;
```

**Trap:** `AVG` ignores NULL. If the statement says "missing fare counts as 0", write `AVG(COALESCE(fare, 0))` (= 69).

**Integer division trap:** in PostgreSQL `7 / 2 = 3`. Cast first: `7::numeric / 2 = 3.5`, or `1.0 * a / b`.

## 2. GROUP BY: one row per group

![GROUP BY collapses each group into one row](/lessons/aggregate-and-built-in-functions/group-by.svg)

```sql
SELECT city, tier,
       COUNT(*)  AS trips,
       SUM(fare) AS revenue
FROM trips
GROUP BY city, tier
ORDER BY city, tier;
```

| city | tier | trips | revenue |
|---|---|---|---|
| HCMC | bike | 1 | 40 |
| HCMC | car | 2 | 150 |
| Hanoi | bike | 1 | 35 |
| Hanoi | car | 1 | 120 |

Rule: every column in SELECT is either in `GROUP BY` or inside an aggregate.

## 3. WHERE vs HAVING

- `WHERE` filters **rows before** grouping.
- `HAVING` filters **groups after** aggregation (it can use aggregates).

![WHERE filters rows, HAVING filters groups](/lessons/aggregate-and-built-in-functions/where-vs-having.svg)

```sql
SELECT city, AVG(fare) AS avg_fare
FROM trips
WHERE status = 'completed'      -- row filter
GROUP BY city
HAVING COUNT(*) >= 2;           -- group filter
```

## 4. CASE: conditional logic

```sql
SELECT trip_id, distance_km,
       CASE
         WHEN distance_km < 5  THEN 'short'
         WHEN distance_km < 10 THEN 'medium'
         ELSE 'long'
       END AS distance_band
FROM trips;
```

- Conditions are checked **top to bottom**; the first true one wins, so order bands from smallest up.
- Without `ELSE`, unmatched rows get NULL.
- Watch boundaries: is 5 km "short" or "medium"? Follow the statement (`<` vs `<=`).

### Conditional aggregation (pivot)

Put CASE inside an aggregate to count or sum by category in one row:

```sql
SELECT city,
       COUNT(*) FILTER (WHERE status = 'completed') AS completed,
       SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled,
       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'cancelled') / COUNT(*), 1) AS cancel_rate_pct
FROM trips
GROUP BY city;
```

`FILTER (WHERE …)` is the PostgreSQL shortcut; `SUM(CASE …)` works everywhere.

## 5. Text functions

| Function | Example | Result |
|---|---|---|
| `TRIM(s)` | `TRIM('  Hanoi ')` | `'Hanoi'` |
| `LOWER` / `UPPER` | `LOWER('HaNoi')` | `'hanoi'` |
| `INITCAP` | `INITCAP('nguyen van a')` | `'Nguyen Van A'` |
| `LENGTH` | `LENGTH('abc')` | 3 |
| `REPLACE` | `REPLACE('0901-234', '-', '')` | `'0901234'` |
| `SUBSTRING` / `LEFT` / `RIGHT` | `LEFT('VN-123', 2)` | `'VN'` |
| `SPLIT_PART` | `SPLIT_PART('a@b.com', '@', 2)` | `'b.com'` |
| `CONCAT` / `\|\|` | `first \|\| ' ' \|\| last` | joined text |
| `REGEXP_REPLACE` | `REGEXP_REPLACE(s, '\s+', ' ', 'g')` | collapse spaces |

Clean before you compare or group: `GROUP BY LOWER(TRIM(city))` so `'Hanoi '` and `'hanoi'` land in one group.

Splitting text into words: `UNNEST(STRING_TO_ARRAY(LOWER(feedback), ' '))` returns one row per word, which you can then `GROUP BY` and count.

## 6. Number functions

`ROUND(x, 2)`, `CEIL`, `FLOOR`, `ABS`, `GREATEST(a, b)`, `LEAST(a, b)`. Protect divisions with `NULLIF`:

```sql
SELECT city, SUM(fare) / NULLIF(SUM(distance_km), 0) AS fare_per_km
FROM trips GROUP BY city;   -- NULL instead of a division-by-zero error
```

## 7. Date functions (PostgreSQL)

| Function | Example | Result |
|---|---|---|
| `DATE_TRUNC('month', ts)` | 2026-03-17 10:00 | 2026-03-01 00:00 |
| `EXTRACT(HOUR FROM ts)` | 08:10 | 8 |
| `EXTRACT(DOW FROM ts)` | Sunday | 0 (Sunday) … 6 (Saturday) |
| `ts::date` | 2026-03-01 08:10 | 2026-03-01 |
| `TO_CHAR(ts, 'YYYY-MM')` | | `'2026-03'` |
| `ts + INTERVAL '7 days'` | | a week later |
| `AGE(a, b)` / `a - b` | | interval between two moments |

```sql
SELECT DATE_TRUNC('day', started_at)::date AS trip_day, COUNT(*) AS trips
FROM trips
WHERE started_at < '2026-03-03'          -- cutoff: everything before Mar 3
GROUP BY 1
ORDER BY 1;
```

`GROUP BY 1` means "group by the first selected column".

## Checklist

- `COUNT(*)` or `COUNT(col)`? Should NULL count?
- Integer division avoided (cast to numeric)?
- CASE branches ordered correctly, boundaries `<` vs `<=` as in the statement?
- Text cleaned (TRIM/LOWER) before grouping or comparing?
- Divisions protected with `NULLIF(…, 0)`, rounding as the statement says?
