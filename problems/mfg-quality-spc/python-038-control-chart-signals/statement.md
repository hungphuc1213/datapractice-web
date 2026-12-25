# Control Chart: Signal or Noise?

> Topic: **Quality and SPC** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. The saw cuts tubes of about 50 mm. Samples 1 to 20 come from a period known to be stable. Which later samples need a reaction?

## Data

**`samples`**

| Column | Type | Description |
|---|---|---|
| `sample_no` | int | Number in order of time (rows are not sorted) |
| `length_mm` | float | Measured length |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(samples):
    ...
```

## Requirements

- Mean and standard deviation (`ddof=1`) from samples **1 to 20 only**. `low` and `high` = mean ∓ 3 standard deviations, 3 decimals.
- `run_length` = how many samples in a row, up to this one, lie on the same side of the mean (count from sample 1).
- `signal`: `outside limits` when the length is outside the unrounded limits; otherwise `shift` when `run_length` is at least 8.
- Return only samples after number 20 that have a signal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sample_no` | Sample |
| 2 | `length_mm` | Length |
| 3 | `low` | Lower limit |
| 4 | `high` | Upper limit |
| 5 | `run_length` | Samples on one side |
| 6 | `signal` | outside limits or shift |

**Sorting:** `sample_no`. **Row order is checked.**

## Example output on the sample data (7/7 rows)

| sample_no | length_mm | low | high | run_length | signal |
|---|---|---|---|---|---|
| 23 | 48.98 | 49.38 | 50.597 | 2 | outside limits |
| 32 | 50.25 | 49.38 | 50.597 | 8 | shift |
| 33 | 50.15 | 49.38 | 50.597 | 9 | shift |
| 34 | 50.15 | 49.38 | 50.597 | 10 | shift |
| 35 | 50.22 | 49.38 | 50.597 | 11 | shift |
| 36 | 50.18 | 49.38 | 50.597 | 12 | shift |
| 37 | 50.22 | 49.38 | 50.597 | 13 | shift |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
