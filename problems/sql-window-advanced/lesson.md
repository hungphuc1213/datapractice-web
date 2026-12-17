# Advanced Window Functions

You already know PARTITION BY, ROW_NUMBER, RANK, LAG and running totals. This lesson goes deeper into frames, percentile functions and three patterns you meet at work: gaps & islands, sessionization and keeping the latest record.

## 1. Frames: ROWS vs RANGE

The frame decides which rows around the current row enter the calculation.

```sql
SUM(boxes) OVER (PARTITION BY kitchen ORDER BY day
                 ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)                   -- last 7 rows
SUM(boxes) OVER (PARTITION BY kitchen ORDER BY day
                 RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW)  -- 7 calendar days
```

| day | boxes | ROWS 6 PRECEDING | RANGE 6 days |
|---|---|---|---|
| 03-01 | 10 | 10 | 10 |
| 03-02 | 20 | 30 | 30 |
| 03-07 | 5 | 35 | 35 |
| 03-09 | 8 | 43 | 13 |

On 03-09 the 7-calendar-day window is 03-03 … 03-09, which only holds 03-07 and 03-09. `ROWS` still takes 03-01 and 03-02. When days are missing, "the last 7 days" needs `RANGE` with an INTERVAL (or a complete date spine first).

**Default frame**: with `ORDER BY` and no frame you get `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`. Rows that tie on the ORDER BY column are **peers** and get the same running total. To accumulate row by row, write `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` and add a tie-breaker so the order is unique.

## 2. Percentiles: PERCENT_RANK, CUME_DIST, NTILE

For orders = 40, 55, 55, 90 (ascending):

| orders | RANK | PERCENT_RANK | CUME_DIST |
|---|---|---|---|
| 40 | 1 | 0.000 | 0.25 |
| 55 | 2 | 0.333 | 0.75 |
| 55 | 2 | 0.333 | 0.75 |
| 90 | 4 | 1.000 | 1.00 |

- `PERCENT_RANK() = (rank − 1) / (rows − 1)`: from 0 to 1.
- `CUME_DIST()` = share of rows with a value ≤ the current row.
- `NTILE(4)` makes 4 groups of **equal size**; not the same as 4 equal value ranges.

The first two return double precision: `ROUND(x::numeric, 3)`.

## 3. Median and percentiles: PERCENTILE_CONT

```sql
SELECT city,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY minutes) AS median_minutes,
       PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY minutes) AS p90_minutes
FROM deliveries
GROUP BY city;
```

This is an **ordered-set aggregate**, used with GROUP BY like SUM. `PERCENTILE_CONT` interpolates (an even count → the average of the two middle values); `PERCENTILE_DISC` returns an actual value. The median resists outliers far better than the mean.

## 4. Gaps & islands: consecutive days

Within a run of consecutive days, `day − ROW_NUMBER()` stays constant:

| login_day | rn | login_day − rn |
|---|---|---|
| 03-01 | 1 | 02-28 |
| 03-02 | 2 | 02-28 |
| 03-03 | 3 | 02-28 |
| 03-06 | 4 | 03-02 |
| 03-07 | 5 | 03-02 |

```sql
WITH g AS (
    SELECT player_id, login_day,
           login_day - (ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY login_day))::int AS grp
    FROM logins
)
SELECT player_id, MIN(login_day) AS run_start, COUNT(*) AS run_days
FROM g
GROUP BY player_id, grp;
```

Each `grp` value is one "island" (a consecutive run). The trick needs exactly one row per player and day; if there are duplicates, `SELECT DISTINCT` first.

## 5. Sessionization with LAG

A new session starts when the gap to the previous event is larger than a threshold:

```sql
WITH f AS (
    SELECT player_id, opened_at,
           CASE WHEN opened_at - LAG(opened_at) OVER (PARTITION BY player_id ORDER BY opened_at)
                     <= INTERVAL '30 minutes'
                THEN 0 ELSE 1 END AS new_session
    FROM app_opens
)
SELECT player_id, opened_at,
       SUM(new_session) OVER (PARTITION BY player_id ORDER BY opened_at) AS session_no
FROM f;
```

The first row has LAG = NULL; a NULL condition is not true, so it falls to ELSE and starts a session. A running sum of the flags numbers the sessions.

## 6. The latest record per group

```sql
WITH r AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id
                                 ORDER BY updated_at DESC, change_id DESC) AS rn
    FROM address_changes
)
SELECT * FROM r WHERE rn = 1;
```

- `ROW_NUMBER` guarantees exactly one row; `RANK` would keep every tied row.
- Joining on `MAX(updated_at)` returns two rows when two records share the timestamp.
- Always add a tie-breaker (here `change_id`) so the order is unique.

## Checklist

- "Last N days" with missing days: `RANGE` + INTERVAL.
- Row-by-row running totals: write `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`.
- Median with `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY …)`.
- Gaps & islands: `day − ROW_NUMBER()`.
- Latest record: `ROW_NUMBER() … = 1` with a tie-breaker.
