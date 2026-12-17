# Day-over-Day Change (shift, diff, pct_change)

> Topic: **Dates & Time Series** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. The daily report compares each day's revenue with the previous day.

This problem only uses the `charging_sessions` table.

## Data

**`charging_sessions`**

| Column | Type | Description |
|---|---|---|
| `session_id` | int | Session ID (unique) |
| `station_id` | int | Station (`stations.station_id`) |
| `vehicle_id` | str | Vehicle plate, e.g. `'51K-123.45'` |
| `start_time` | datetime64 | Plug-in time |
| `end_time` | datetime64 | Unplug time (always after `start_time`, may be the next day) |
| `energy_kwh` | float | Energy delivered (kWh) |
| `cost_usd` | float | Amount paid (USD) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(charging_sessions):
    ...
```

## Requirements

- Daily revenue = sum of `cost_usd` per day of `start_time`, **only days that have sessions** (no resample).
- `prev_revenue` = revenue of the previous row (`shift(1)`), `change` = difference (`diff()`), `change_pct` = `pct_change() * 100`.
- Round all money values to **2 decimals** and `change_pct` to **1 decimal**; the first day has missing values.
- Return `date` (`'YYYY-MM-DD'`), `revenue`, `prev_revenue`, `change`, `change_pct`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `date` | 'YYYY-MM-DD' |
| 2 | `revenue` | Revenue that day |
| 3 | `prev_revenue` | Previous day with sessions |
| 4 | `change` | Difference |
| 5 | `change_pct` | Change in % |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (9/9 rows)

| date | revenue | prev_revenue | change | change_pct |
|---|---|---|---|---|
| 2026-07-01 | 19.83 | NaN | NaN | NaN |
| 2026-07-02 | 27.16 | 19.83 | 7.33 | 37 |
| 2026-07-03 | 24.9 | 27.16 | -2.26 | -8.3 |
| 2026-07-04 | 24.96 | 24.9 | 0.06 | 0.2 |
| 2026-07-06 | 69.87 | 24.96 | 44.91 | 179.9 |
| 2026-07-07 | 46.12 | 69.87 | -23.75 | -34 |
| 2026-07-08 | 49.67 | 46.12 | 3.55 | 7.7 |
| 2026-07-09 | 20.56 | 49.67 | -29.11 | -58.6 |
| 2026-07-10 | 16.56 | 20.56 | -4 | -19.5 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
