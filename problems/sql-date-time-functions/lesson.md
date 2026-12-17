# Date & Time Functions

Almost every report has a time axis: revenue per month, orders per hour, new customers per week. This lesson covers the PostgreSQL date and time functions analysts use every day, and their usual traps.

Example table `orders`:

| order_id | ordered_at | delivered_at | amount |
|---|---|---|---|
| 1 | 2025-12-31 21:40:00 | 2025-12-31 22:55:30 | 120000 |
| 2 | 2026-01-01 08:05:00 | NULL | 45000 |
| 3 | 2026-01-14 23:59:30 | 2026-01-15 00:30:00 | 80000 |

## 1. DATE, TIMESTAMP and INTERVAL

- `DATE`: a day only (`2026-01-14`).
- `TIMESTAMP`: day + time (`2026-01-14 23:59:30`).
- `INTERVAL`: a length of time (`1 day 02:15:00`).

```sql
SELECT ordered_at::date                AS order_day,   -- drops the time
       ordered_at + INTERVAL '2 hours' AS plus_2h,
       DATE '2026-01-31' - DATE '2026-01-01' AS days  -- 30 (INTEGER)
FROM orders;
```

`DATE - DATE` returns a **number of days** (integer). `TIMESTAMP - TIMESTAMP` returns an **INTERVAL**.

## 2. DATE_TRUNC: back to the start of the period

```sql
SELECT DATE_TRUNC('month', ordered_at)::date AS month_start,
       SUM(amount) AS revenue
FROM orders
GROUP BY 1
ORDER BY 1;
```

`DATE_TRUNC('month', …)` keeps year and month and resets the rest. Common levels: `'day'`, `'week'` (Monday), `'month'`, `'quarter'`, `'year'`. It returns a TIMESTAMP, so cast `::date` for a clean value.

Do not group by `EXTRACT(MONTH …)` when the data spans several years: January 2025 and January 2026 would merge.

## 3. EXTRACT: one part of a date or time

| Expression | Result for `2026-01-14 23:59:30` |
|---|---|
| `EXTRACT(YEAR FROM ts)` | 2026 |
| `EXTRACT(MONTH FROM ts)` | 1 |
| `EXTRACT(QUARTER FROM ts)` | 1 |
| `EXTRACT(HOUR FROM ts)` | 23 |
| `EXTRACT(DOW FROM ts)` | 3 (Sunday = 0) |
| `EXTRACT(ISODOW FROM ts)` | 3 (Monday = 1 … Sunday = 7) |

`EXTRACT` returns numeric: cast `::int` for an integer. For weekdays, statements usually follow ISO, so use `ISODOW`.

## 4. Half-open ranges

To take the orders of the 7 days 2026-01-08 … 2026-01-14 from a TIMESTAMP column:

```sql
-- Wrong: '2026-01-14' means 2026-01-14 00:00:00, the whole 14th is lost
WHERE ordered_at BETWEEN '2026-01-08' AND '2026-01-14'

-- Right: >= the first day, < the day after the last day
WHERE ordered_at >= DATE '2026-01-08'
  AND ordered_at <  DATE '2026-01-15'
```

A **half-open** range `[start, end + 1)` works whatever the time part is, including 23:59:59.999.

## 5. Durations: EPOCH and AGE

```sql
SELECT order_id,
       EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60 AS minutes
FROM orders
WHERE delivered_at IS NOT NULL;
```

Order 1 took 75.5 minutes. `EXTRACT(MINUTE FROM interval)` only reads the minutes field (15) and loses the hour, so to turn a whole interval into minutes or hours use `EPOCH` (total seconds).

`AGE(later, earlier)` returns years, months and days following the calendar:

```sql
SELECT EXTRACT(YEAR FROM AGE(DATE '2026-01-01', DATE '2000-12-31'));  -- 25
```

Computing an age as `2026 - birth year` is wrong for people whose birthday has not come yet that year.

## 6. TO_CHAR: formatting for display

| Pattern | Result |
|---|---|
| `TO_CHAR(ts, 'YYYY-MM')` | `2026-01` |
| `TO_CHAR(ts, 'YYYY-"Q"Q')` | `2026-Q1` |
| `TO_CHAR(ts, 'FMDay')` | `Wednesday` |
| `TO_CHAR(ts, 'DD/MM/YYYY HH24:MI')` | `14/01/2026 23:59` |

- Text in double quotes (`"Q"`) is printed as is; a bare `Q` is the quarter number.
- `Day` pads to 9 characters; the `FM` prefix removes the padding.
- TO_CHAR returns text: **sort by the date**, not by the label.

## 7. A fixed reference date

Exercises use a fixed date (for example `DATE '2026-03-15'`) instead of `CURRENT_DATE`, so the result does not change with the day you submit. At work, `CURRENT_DATE` and `NOW()` give the current date and time.

## Checklist

- Group with `DATE_TRUNC`, not `EXTRACT(MONTH)`, when there are several years.
- Filter TIMESTAMPs with a half-open range `>=` … `<`.
- Turn an INTERVAL into minutes or hours with `EXTRACT(EPOCH …)`.
- Compute ages and months with `AGE`.
- Sort by the date value, display with `TO_CHAR`.
