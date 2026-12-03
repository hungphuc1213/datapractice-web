# Station Daily KPI Report

> Topic: **Working with Dates & Time Series** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. The network operations centre wants, for every station and every day of the period, the energy delivered, a 7-day rolling total and the busiest day flag.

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

- Grid: every station in `stations` × every day from the first to the last session date; `energy_kwh` = energy of sessions starting that day (0 when none).
- `rolling_7d` = sum of the station's energy over the current and the 6 previous days (`rolling(7, min_periods=1).sum()` per station).
- `is_best_day` = `True` on the day with the station's highest energy (first such day on ties; all `False` for a station that never charged).
- Round energies to **2 decimals**. Return `station_id`, `date` (`'YYYY-MM-DD'`), `energy_kwh`, `rolling_7d`, `is_best_day`, sorted by `station_id`, then `date`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `station_id` | Station |
| 2 | `date` | 'YYYY-MM-DD' |
| 3 | `energy_kwh` | Energy that day |
| 4 | `rolling_7d` | 7-day rolling total |
| 5 | `is_best_day` | True on the station's best day |

**Sorting:** `station_id`, then `date`, both ascending. **Row order is checked.**

## Example output on the sample data (40/40 rows)

| station_id | date | energy_kwh | rolling_7d | is_best_day |
|---|---|---|---|---|
| 1 | 2026-07-01 | 0 | 0 | False |
| 1 | 2026-07-02 | 123.03 | 123.03 | False |
| 1 | 2026-07-03 | 113.18 | 236.21 | False |
| 1 | 2026-07-04 | 43.67 | 279.88 | False |
| 1 | 2026-07-05 | 0 | 279.88 | False |
| 1 | 2026-07-06 | 126.36 | 406.24 | False |
| 1 | 2026-07-07 | 136.85 | 543.09 | True |
| 1 | 2026-07-08 | 85.37 | 628.46 | False |
| 1 | 2026-07-09 | 64.07 | 569.5 | False |
| 1 | 2026-07-10 | 0 | 456.32 | False |
| 2 | 2026-07-01 | 16.07 | 16.07 | False |
| 2 | 2026-07-02 | 18.55 | 34.62 | False |
| 2 | 2026-07-03 | 0 | 34.62 | False |
| 2 | 2026-07-04 | 77.73 | 112.35 | False |
| 2 | 2026-07-05 | 0 | 112.35 | False |
| 2 | 2026-07-06 | 132.71 | 245.06 | True |
| 2 | 2026-07-07 | 90.13 | 335.19 | False |
| 2 | 2026-07-08 | 32.06 | 351.18 | False |
| 2 | 2026-07-09 | 0 | 332.63 | False |
| 2 | 2026-07-10 | 34.38 | 367.01 | False |
| 3 | 2026-07-01 | 82.58 | 82.58 | False |
| 3 | 2026-07-02 | 0 | 82.58 | False |
| 3 | 2026-07-03 | 0 | 82.58 | False |
| 3 | 2026-07-04 | 0 | 82.58 | False |
| 3 | 2026-07-05 | 0 | 82.58 | False |
| 3 | 2026-07-06 | 80.14 | 162.72 | False |
| 3 | 2026-07-07 | 0 | 162.72 | False |
| 3 | 2026-07-08 | 108.37 | 188.51 | True |
| 3 | 2026-07-09 | 42.64 | 231.15 | False |
| 3 | 2026-07-10 | 43.33 | 274.48 | False |
| 4 | 2026-07-01 | 0 | 0 | False |
| 4 | 2026-07-02 | 0 | 0 | False |
| 4 | 2026-07-03 | 0 | 0 | False |
| 4 | 2026-07-04 | 0 | 0 | False |
| 4 | 2026-07-05 | 0 | 0 | False |
| 4 | 2026-07-06 | 0 | 0 | False |
| 4 | 2026-07-07 | 0 | 0 | False |
| 4 | 2026-07-08 | 0 | 0 | False |
| 4 | 2026-07-09 | 0 | 0 | False |
| 4 | 2026-07-10 | 0 | 0 | False |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
