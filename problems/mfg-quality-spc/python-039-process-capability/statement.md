# Centre It or Replace It?

> Topic: **Quality and SPC** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. Four lathes turn the same axle. Some are precise but badly adjusted, one simply varies too much. The first costs ten minutes, the second a new machine.

## Data

**`measurements`**

| Column | Type | Description |
|---|---|---|
| `machine` | str | Machine |
| `diameter_mm` | float | Diameter |

**`spec`**

| Column | Type | Description |
|---|---|---|
| `part` | str | Part |
| `lower_spec` | float | Lower specification limit |
| `upper_spec` | float | Upper specification limit |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(measurements, spec):
    ...
```

## Requirements

- `cp` = (upper − lower) / (6 × standard deviation), `cpk` = the **smaller** distance from the mean to a limit / (3 × standard deviation). Sample standard deviation (`ddof=1`).
- `advice`: `cpk` ≥ 1.33 → `Capable`; otherwise `cp` ≥ 1.33 → `Centre the process`; otherwise `Reduce the variation`. Decide with unrounded values.
- `mean` and `std` with 3 decimals, `cp` and `cpk` with 2.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `machine` | Machine |
| 2 | `mean` | Mean |
| 3 | `std` | Standard deviation |
| 4 | `cp` | Potential capability |
| 5 | `cpk` | Real capability |
| 6 | `advice` | What to do |

**Sorting:** `machine` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| machine | mean | std | cp | cpk | advice |
|---|---|---|---|---|---|
| Lathe 1 | 20 | 0.113 | 1.77 | 1.77 | Capable |
| Lathe 2 | 20.352 | 0.073 | 2.73 | 1.13 | Centre the process |
| Lathe 3 | 20.03 | 0.197 | 1.02 | 0.97 | Reduce the variation |
| Lathe 4 | 19.747 | 0.101 | 1.99 | 1.15 | Centre the process |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
