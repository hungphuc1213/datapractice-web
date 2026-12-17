# Days Between Charging Visits

> Topic: **Dates & Time Series** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. Retention looks at how long vehicles wait between charging sessions.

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

- For each session, `prev_start` = the same vehicle's previous `start_time` (`groupby(...).shift(1)` after sorting by vehicle and time).
- `hours_since_prev` = hours between `prev_start` and `start_time`, rounded to **1 decimal**; missing for a vehicle's first session.
- Return `session_id`, `vehicle_id`, `hours_since_prev`, sorted by `vehicle_id`, then `start_time`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `session_id` | Session |
| 2 | `vehicle_id` | Vehicle |
| 3 | `hours_since_prev` | Hours since the vehicle's previous session |

**Sorting:** `vehicle_id`, then `start_time`. **Row order is checked.**

## Example output on the sample data (34/34 rows)

| session_id | vehicle_id | hours_since_prev |
|---|---|---|
| 4 | 29E-576.68 | NaN |
| 14 | 29E-576.68 | 96.4 |
| 3 | 29E-814.79 | NaN |
| 19 | 29E-814.79 | 118.4 |
| 29 | 29E-814.79 | 61.8 |
| 9 | 29E-872.21 | NaN |
| 26 | 29E-872.21 | 103.8 |
| 2 | 30H-511.68 | NaN |
| 5 | 30H-511.68 | 26 |
| 8 | 30H-511.68 | 28.2 |
| 10 | 30H-511.68 | 19.5 |
| 12 | 30H-511.68 | 35.2 |
| 16 | 30H-511.68 | 11.8 |
| 33 | 30H-511.68 | 96 |
| 6 | 43A-349.34 | NaN |
| 7 | 43A-349.34 | 12 |
| 24 | 43A-349.34 | 118.3 |
| 32 | 43A-349.34 | 49 |
| 13 | 43A-484.93 | NaN |
| 18 | 43A-484.93 | 12 |
| 23 | 43A-484.93 | 22.5 |
| 28 | 43A-484.93 | 41 |
| 1 | 43A-495.81 | NaN |
| 11 | 43A-495.81 | 80.8 |
| 21 | 43A-495.81 | 60.5 |
| 30 | 43A-495.81 | 51.5 |
| 15 | 43A-919.72 | NaN |
| 17 | 43A-919.72 | 5.6 |
| 22 | 43A-919.72 | 23.4 |
| 20 | 51K-704.32 | NaN |
| 25 | 51K-704.32 | 37.4 |
| 27 | 51K-704.32 | 1.8 |
| 31 | 51K-704.32 | 25.8 |
| 34 | 51K-919.97 | NaN |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
