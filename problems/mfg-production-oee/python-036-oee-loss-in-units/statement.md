# OEE Losses in Units

> Topic: **Production and OEE** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. The supervisor does not think in percentages. Translate the losses of each line into parts that were never made or had to be thrown away.

## Data

**`shifts`**

| Column | Type | Description |
|---|---|---|
| `shift_date` | datetime64 | Date |
| `line` | str | Line |
| `planned_min` | int | Planned minutes |
| `run_min` | int | Minutes running |
| `ideal_cycle_min` | float | Ideal minutes per unit |
| `total_units` | int | Units made |
| `good_units` | int | Good units |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(shifts):
    ...
```

## Requirements

- Sum over the shifts of a line: `possible` = planned / ideal cycle; `lost_downtime` = (planned − run) / ideal cycle; `lost_speed` = run / ideal cycle − total units; `lost_quality` = total − good. 0 decimals.
- Check: possible − the three losses = good units.
- `oee_pct` = good units / possible × 100, 1 decimal. `biggest_loss` = `Downtime`, `Speed` or `Quality`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `line` | Line |
| 2 | `possible` | Units possible |
| 3 | `lost_downtime` | Lost to downtime |
| 4 | `lost_speed` | Lost to speed |
| 5 | `lost_quality` | Lost to quality |
| 6 | `oee_pct` | OEE |
| 7 | `biggest_loss` | Biggest loss |

**Sorting:** `line` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| line | possible | lost_downtime | lost_speed | lost_quality | oee_pct | biggest_loss |
|---|---|---|---|---|---|---|
| Line 1 | 1800 | 418 | 93 | 40 | 69.4 | Downtime |
| Line 2 | 5400 | 334 | 1560 | 73 | 63.6 | Speed |
| Line 3 | 1575 | 149 | 132 | 186 | 70.3 | Quality |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
