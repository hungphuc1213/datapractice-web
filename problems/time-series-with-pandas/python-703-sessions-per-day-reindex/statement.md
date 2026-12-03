# Sessions per Station per Day (date_range + reindex)

> Topic: **Working with Dates & Time Series** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. Uptime monitoring needs a full grid: every station × every day of the period, with the number of sessions (0 when none).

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

- Days: from the first to the last `start_time` date (`pd.date_range(..., freq='D')`). Stations: every station in `stations`, even without sessions.
- `sessions` = number of sessions starting that day at that station.
- Return `station_id`, `date` (`'YYYY-MM-DD'`), `sessions`, sorted by `station_id`, then `date`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `station_id` | Station |
| 2 | `date` | 'YYYY-MM-DD' |
| 3 | `sessions` | Sessions that day |

**Sorting:** `station_id`, then `date`, both ascending. **Row order is checked.**

## Example output on the sample data (40/40 rows)

| station_id | date | sessions |
|---|---|---|
| 1 | 2026-07-01 | 0 |
| 1 | 2026-07-02 | 2 |
| 1 | 2026-07-03 | 2 |
| 1 | 2026-07-04 | 1 |
| 1 | 2026-07-05 | 0 |
| 1 | 2026-07-06 | 2 |
| 1 | 2026-07-07 | 2 |
| 1 | 2026-07-08 | 1 |
| 1 | 2026-07-09 | 2 |
| 1 | 2026-07-10 | 0 |
| 2 | 2026-07-01 | 1 |
| 2 | 2026-07-02 | 1 |
| 2 | 2026-07-03 | 0 |
| 2 | 2026-07-04 | 2 |
| 2 | 2026-07-05 | 0 |
| 2 | 2026-07-06 | 4 |
| 2 | 2026-07-07 | 2 |
| 2 | 2026-07-08 | 1 |
| 2 | 2026-07-09 | 0 |
| 2 | 2026-07-10 | 1 |
| 3 | 2026-07-01 | 2 |
| 3 | 2026-07-02 | 0 |
| 3 | 2026-07-03 | 0 |
| 3 | 2026-07-04 | 0 |
| 3 | 2026-07-05 | 0 |
| 3 | 2026-07-06 | 2 |
| 3 | 2026-07-07 | 0 |
| 3 | 2026-07-08 | 2 |
| 3 | 2026-07-09 | 2 |
| 3 | 2026-07-10 | 2 |
| 4 | 2026-07-01 | 0 |
| 4 | 2026-07-02 | 0 |
| 4 | 2026-07-03 | 0 |
| 4 | 2026-07-04 | 0 |
| 4 | 2026-07-05 | 0 |
| 4 | 2026-07-06 | 0 |
| 4 | 2026-07-07 | 0 |
| 4 | 2026-07-08 | 0 |
| 4 | 2026-07-09 | 0 |
| 4 | 2026-07-10 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
