# Cumulative Energy per Vehicle

> Topic: **Dates & Time Series** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. The loyalty programme rewards vehicles by cumulative energy.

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

- Order sessions by `vehicle_id`, then `start_time`.
- `visit_no` = 1 for the vehicle's first session, 2 for the second…; `cumulative_kwh` = running total of `energy_kwh` for the vehicle (2 decimals).
- Return `session_id`, `vehicle_id`, `visit_no`, `cumulative_kwh`, in that order.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `session_id` | Session |
| 2 | `vehicle_id` | Vehicle |
| 3 | `visit_no` | 1, 2, 3… per vehicle |
| 4 | `cumulative_kwh` | Running total of energy |

**Sorting:** `vehicle_id`, then `start_time`. **Row order is checked.**

## Example output on the sample data (34/34 rows)

| session_id | vehicle_id | visit_no | cumulative_kwh |
|---|---|---|---|
| 4 | 29E-576.68 | 1 | 18.55 |
| 14 | 29E-576.68 | 2 | 29.87 |
| 3 | 29E-814.79 | 1 | 30.57 |
| 19 | 29E-814.79 | 2 | 61.29 |
| 29 | 29E-814.79 | 3 | 90.65 |
| 9 | 29E-872.21 | 1 | 64.84 |
| 26 | 29E-872.21 | 2 | 96.9 |
| 2 | 30H-511.68 | 1 | 16.07 |
| 5 | 30H-511.68 | 2 | 115.8 |
| 8 | 30H-511.68 | 3 | 207.49 |
| 10 | 30H-511.68 | 4 | 251.16 |
| 12 | 30H-511.68 | 5 | 269.31 |
| 16 | 30H-511.68 | 6 | 324.93 |
| 33 | 30H-511.68 | 7 | 351.58 |
| 6 | 43A-349.34 | 1 | 23.3 |
| 7 | 43A-349.34 | 2 | 44.79 |
| 24 | 43A-349.34 | 3 | 110.66 |
| 32 | 43A-349.34 | 4 | 145.04 |
| 13 | 43A-484.93 | 1 | 61.99 |
| 18 | 43A-484.93 | 2 | 104.49 |
| 23 | 43A-484.93 | 3 | 161.68 |
| 28 | 43A-484.93 | 4 | 213.3 |
| 1 | 43A-495.81 | 1 | 52.01 |
| 11 | 43A-495.81 | 2 | 64.9 |
| 21 | 43A-495.81 | 3 | 91.84 |
| 30 | 43A-495.81 | 4 | 104.29 |
| 15 | 43A-919.72 | 1 | 95.64 |
| 17 | 43A-919.72 | 2 | 118.91 |
| 22 | 43A-919.72 | 3 | 198.57 |
| 20 | 51K-704.32 | 1 | 63.19 |
| 25 | 51K-704.32 | 2 | 148.56 |
| 27 | 51K-704.32 | 3 | 191.06 |
| 31 | 51K-704.32 | 4 | 204.34 |
| 34 | 51K-919.97 | 1 | 16.68 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
