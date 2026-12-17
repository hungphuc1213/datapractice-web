# 3-Day Rolling Average of Energy

> Topic: **Dates & Time Series** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **VoltCharge**, a (fictional) electric-vehicle charging network in Vietnam. `charging_sessions` has one row per charging session and `stations` describes the stations. Daily numbers are noisy. The dashboard shows a 3-day rolling average of daily energy.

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

- Daily energy as in the resample problem (days without sessions = 0).
- `rolling_3d` = mean of the current day and the 2 previous days (`rolling(3).mean()`); missing for the first 2 days. Round both to **2 decimals**.
- Return `date` (`'YYYY-MM-DD'`), `energy_kwh`, `rolling_3d`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `date` | 'YYYY-MM-DD' |
| 2 | `energy_kwh` | Daily energy |
| 3 | `rolling_3d` | 3-day rolling mean (NaN for the first 2 days) |

**Sorting:** `date` ascending. **Row order is checked.**

## Example output on the sample data (10/10 rows)

| date | energy_kwh | rolling_3d |
|---|---|---|
| 2026-07-01 | 98.65 | NaN |
| 2026-07-02 | 141.58 | NaN |
| 2026-07-03 | 113.18 | 117.8 |
| 2026-07-04 | 121.4 | 125.39 |
| 2026-07-05 | 0 | 78.19 |
| 2026-07-06 | 339.21 | 153.54 |
| 2026-07-07 | 226.98 | 188.73 |
| 2026-07-08 | 225.8 | 264 |
| 2026-07-09 | 106.71 | 186.5 |
| 2026-07-10 | 77.71 | 136.74 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
