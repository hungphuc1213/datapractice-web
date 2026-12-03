# Alert Flags when a KPI Deviates

> Course: **KPI Metrics** · Topic: **Setting Targets & Monitoring KPIs** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipPay, a fictional e-wallet. The payments team reports the success rate of each merchant integration every day.

## Data

**`daily_kpi`**

| Column | Type | Description |
|---|---|---|
| `day` | DATE | day |
| `metric` | TEXT | KPI name |
| `value` | NUMERIC | value of the KPI that day |

## Requirements

- For each metric and day, `baseline` = average of the **previous 7 days** of the same metric (the current day excluded), 2 decimals.
- Only days with 7 previous days of data.
- `deviation_pct` = (value - baseline) / baseline × 100, 2 decimals (from the unrounded baseline).
- `status` = 'ALERT' when |deviation_pct| > 20, else 'OK'.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `metric` | KPI |
| 2 | `day` | day |
| 3 | `value` | value |
| 4 | `baseline` | 7-day average before the day |
| 5 | `deviation_pct` | % deviation from the baseline |
| 6 | `status` | 'ALERT' or 'OK' |

**Sorting:** By `metric` A→Z, then `day`.

## Example output on the sample data (15/15 rows)

| metric | day | value | baseline | deviation_pct | status |
|---|---|---|---|---|---|
| orders | 2026-06-08 | 840 | 1190.71 | -29.45 | ALERT |
| orders | 2026-06-09 | 840 | 1143.2 | -26.52 | ALERT |
| orders | 2026-06-10 | 1152.4 | 1094.8 | 5.26 | OK |
| orders | 2026-06-11 | 720 | 1086.5 | -33.73 | ALERT |
| orders | 2026-06-12 | 1118.4 | 1028.36 | 8.76 | OK |
| orders | 2026-06-13 | 1108.6 | 1019.37 | 8.75 | OK |
| orders | 2026-06-14 | 1129.7 | 1010.49 | 11.8 | OK |
| orders | 2026-06-15 | 1241.4 | 987.01 | 25.77 | ALERT |
| success_rate | 2026-06-08 | 100.2 | 96.29 | 4.07 | OK |
| success_rate | 2026-06-09 | 58.2 | 96.96 | -39.97 | ALERT |
| success_rate | 2026-06-10 | 99.1 | 92.23 | 7.45 | OK |
| success_rate | 2026-06-11 | 94.7 | 91.99 | 2.95 | OK |
| success_rate | 2026-06-12 | 90.1 | 92 | -2.07 | OK |
| success_rate | 2026-06-13 | 58.2 | 91.09 | -36.1 | ALERT |
| success_rate | 2026-06-14 | 99.3 | 85.16 | 16.61 | OK |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
