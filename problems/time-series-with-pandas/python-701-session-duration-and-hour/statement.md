# Charging Session Duration and Start Hour

> Topic: **Dates & Time Series** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. Operations wants each session's duration and when it started.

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

- `duration_min` = minutes between `start_time` and `end_time` (an integer; sessions may cross midnight).
- `start_hour` = hour of `start_time` (0-23); `weekday` = day name of `start_time` in English (e.g. `'Monday'`).
- Return `session_id`, `duration_min`, `start_hour`, `weekday`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `session_id` | Session |
| 2 | `duration_min` | Duration in minutes |
| 3 | `start_hour` | Start hour 0-23 |
| 4 | `weekday` | Day name |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (34/34 rows)

| session_id | duration_min | start_hour | weekday |
|---|---|---|---|
| 1 | 120 | 11 | Wednesday |
| 2 | 60 | 17 | Wednesday |
| 3 | 75 | 23 | Wednesday |
| 4 | 35 | 11 | Thursday |
| 5 | 150 | 19 | Thursday |
| 6 | 35 | 20 | Thursday |
| 7 | 35 | 8 | Friday |
| 8 | 150 | 23 | Friday |
| 9 | 120 | 11 | Saturday |
| 10 | 90 | 18 | Saturday |
| 11 | 45 | 20 | Saturday |
| 12 | 35 | 6 | Monday |
| 13 | 150 | 7 | Monday |
| 14 | 35 | 11 | Monday |
| 15 | 150 | 12 | Monday |
| 16 | 90 | 18 | Monday |
| 17 | 60 | 18 | Monday |
| 18 | 120 | 19 | Monday |
| 19 | 60 | 21 | Monday |
| 20 | 90 | 6 | Tuesday |
| 21 | 75 | 8 | Tuesday |
| 22 | 150 | 17 | Tuesday |
| 23 | 90 | 18 | Tuesday |
| 24 | 90 | 7 | Wednesday |
| 25 | 150 | 19 | Wednesday |
| 26 | 75 | 19 | Wednesday |
| 27 | 90 | 21 | Wednesday |
| 28 | 75 | 11 | Thursday |
| 29 | 45 | 11 | Thursday |
| 30 | 45 | 12 | Thursday |
| 31 | 35 | 23 | Thursday |
| 32 | 120 | 8 | Friday |
| 33 | 75 | 18 | Friday |
| 34 | 35 | 18 | Friday |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
