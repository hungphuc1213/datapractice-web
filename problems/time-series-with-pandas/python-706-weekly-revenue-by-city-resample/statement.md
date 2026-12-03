# Weekly Revenue by City

> Topic: **Working with Dates & Time Series** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. Regional managers get weekly revenue (weeks start on Monday) per city.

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

**`stations`**

| Column | Type | Description |
|---|---|---|
| `station_id` | int | Station ID (unique) |
| `city` | str | City |
| `opened_date` | datetime64 | Opening date |
| `num_ports` | int | Number of charging ports |
| `operator` | str | Operator name |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(charging_sessions, stations):
    ...
```

## Requirements

- Map each session's `city` from `stations`.
- Week = the Monday of the week of `start_time` (`resample('W-MON', label='left', closed='left')` or `dt.to_period('W-SUN').dt.start_time`).
- Per city and week: `revenue` = sum of `cost_usd` (2 decimals), `sessions` = count. Only weeks with sessions.
- Return `city`, `week_start` (`'YYYY-MM-DD'`), `sessions`, `revenue`, sorted by `city`, then `week_start`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | City |
| 2 | `week_start` | Monday of the week |
| 3 | `sessions` | Sessions |
| 4 | `revenue` | Revenue, 2 decimals |

**Sorting:** `city`, then `week_start`, both ascending. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| city | week_start | sessions | revenue |
|---|---|---|---|
| Da Nang | 2026-06-29 | 2 | 16.94 |
| Da Nang | 2026-07-06 | 8 | 59 |
| Hanoi | 2026-06-29 | 4 | 24.07 |
| Hanoi | 2026-07-06 | 8 | 60.33 |
| Ho Chi Minh City | 2026-06-29 | 5 | 55.84 |
| Ho Chi Minh City | 2026-07-06 | 7 | 83.45 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
