# Daily Energy Delivered (resample)

> Topic: **Dates & Time Series** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. Finance wants total energy delivered per calendar day, including days with no session.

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

- Day = date of `start_time`.
- `resample('D')` on `start_time`: every day from the first to the last session day appears; days without sessions get **0**.
- `energy_kwh` rounded to **2 decimals**; `date` as text `'YYYY-MM-DD'`.
- Return `date`, `energy_kwh`, sorted by `date`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `date` | 'YYYY-MM-DD' |
| 2 | `energy_kwh` | Energy that day, 2 decimals |

**Sorting:** `date` ascending. **Row order is checked.**

## Example output on the sample data (10/10 rows)

| date | energy_kwh |
|---|---|
| 2026-07-01 | 98.65 |
| 2026-07-02 | 141.58 |
| 2026-07-03 | 113.18 |
| 2026-07-04 | 121.4 |
| 2026-07-05 | 0 |
| 2026-07-06 | 339.21 |
| 2026-07-07 | 226.98 |
| 2026-07-08 | 225.8 |
| 2026-07-09 | 106.71 |
| 2026-07-10 | 77.71 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
