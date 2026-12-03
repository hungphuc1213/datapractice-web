# Peak-Hour Share by Station

> Topic: **Working with Dates & Time Series** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. Peak hours are 17:00-20:59 (start hour 17 to 20 inclusive). Pricing wants the share of each station's sessions that start in peak hours.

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

- `is_peak` = start hour between 17 and 20 inclusive.
- Per station: `sessions`, `peak_sessions`, `peak_share_pct` (1 decimal). Every station in `stations` appears (0 and 0.0 when no sessions).
- Return `station_id`, `city`, `sessions`, `peak_sessions`, `peak_share_pct`, sorted by `peak_share_pct` from high to low, then `station_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `station_id` | Station |
| 2 | `city` | City |
| 3 | `sessions` | Sessions |
| 4 | `peak_sessions` | Sessions starting 17-20h |
| 5 | `peak_share_pct` | Peak share % |

**Sorting:** `peak_share_pct` descending, then `station_id` ascending. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| station_id | city | sessions | peak_sessions | peak_share_pct |
|---|---|---|---|---|
| 1 | Ho Chi Minh City | 12 | 6 | 50 |
| 2 | Hanoi | 12 | 6 | 50 |
| 3 | Da Nang | 10 | 2 | 20 |
| 4 | Ho Chi Minh City | 0 | 0 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
