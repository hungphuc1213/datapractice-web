# Find the Short Stops Nobody Writes Down

> Topic: **Production and OEE** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. Operators record only long breakdowns. The machine log knows better: it stores the second in which every unit was finished. The ideal cycle is 60 seconds.

## Data

**`unit_log`**

| Column | Type | Description |
|---|---|---|
| `machine` | str | Machine |
| `finished_at` | datetime64 | Time a unit was finished (rows are not sorted) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(unit_log):
    ...
```

## Requirements

- Gap = time between two finished units **of the same machine**.
- Short stop: gap above 120 and up to 300 seconds. Long stop: gap above 300 seconds.
- Lost time of a stop = gap − 60 seconds. `short_min` and `long_min` = lost time in minutes, 1 decimal.
- `units` = number of log rows.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `machine` | Machine |
| 2 | `units` | Units |
| 3 | `short_stops` | Short stops |
| 4 | `short_min` | Minutes lost to them |
| 5 | `long_stops` | Long stops |
| 6 | `long_min` | Minutes lost to them |

**Sorting:** `machine` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| machine | units | short_stops | short_min | long_stops | long_min |
|---|---|---|---|---|---|
| M1 | 56 | 10 | 25.5 | 2 | 18.3 |
| M2 | 63 | 9 | 25.5 | 2 | 13.9 |
| M3 | 56 | 7 | 19.1 | 2 | 39.3 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
