# Takt, Bottleneck and Missing Units

> Topic: **Maintenance and Planning** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. Can each line deliver what the customers order per day? Some stations have two workplaces that work in parallel.

## Data

**`stations`**

| Column | Type | Description |
|---|---|---|
| `line` | str | Line |
| `station` | str | Station |
| `cycle_s` | int | Seconds per unit at one workplace |
| `workplaces` | int | Parallel workplaces |

**`demand`**

| Column | Type | Description |
|---|---|---|
| `line` | str | Line |
| `available_min` | int | Working minutes per day |
| `units_per_day` | int | Units ordered per day |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(stations, demand):
    ...
```

## Requirements

- `takt_s` = available seconds / units ordered, 1 decimal.
- Effective cycle of a station = `cycle_s` / `workplaces`. `bottleneck` = station with the longest effective cycle (equal: alphabetically first).
- `capacity` = available seconds / effective cycle of the bottleneck, rounded **down**.
- `missing_units` = units ordered − capacity, at least 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `line` | Line |
| 2 | `takt_s` | Takt time in seconds |
| 3 | `bottleneck` | Bottleneck |
| 4 | `capacity` | Units possible per day |
| 5 | `missing_units` | Units missing per day |

**Sorting:** `line` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| line | takt_s | bottleneck | capacity | missing_units |
|---|---|---|---|---|
| City | 103.4 | Paint | 225 | 36 |
| Kids | 97.8 | Paint | 270 | 6 |
| Mountain | 67.5 | Inspect | 284 | 116 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
