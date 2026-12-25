# The Hospital with the Highest Mortality

> Topic: **Quality and Patient Safety** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. A newspaper prints a ranking by mortality, and the central hospital comes last. It also takes the most severe cases of the region. Compare each hospital with what its own patients would lead you to expect.

## Data

**`results`**

| Column | Type | Description |
|---|---|---|
| `hospital` | str | Hospital |
| `risk_group` | str | Risk of the patients at admission: Low, Medium or High |
| `patients` | int | Patients |
| `deaths` | int | Deaths |

**`reference`**

| Column | Type | Description |
|---|---|---|
| `risk_group` | str | Risk group |
| `expected_rate` | float | Mortality of this group in all hospitals (0.04 = 4%) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(results, reference):
    ...
```

## Requirements

- `crude_rate_pct` = deaths / patients × 100, 2 decimals.
- `expected` = Σ patients × expected rate over the risk groups, 2 decimals.
- `oe_ratio` = observed deaths / expected deaths (unrounded), 2 decimals.
- `reading`: fewer than 5 expected deaths → `Too few cases`; ratio above 1.2 → `Higher than expected`; below 0.8 → `Lower than expected`; otherwise `As expected`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `hospital` | Hospital |
| 2 | `patients` | Patients |
| 3 | `deaths` | Observed deaths |
| 4 | `crude_rate_pct` | Crude mortality |
| 5 | `expected` | Expected deaths |
| 6 | `oe_ratio` | Observed / expected |
| 7 | `reading` | Reading |

**Sorting:** `hospital`. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| hospital | patients | deaths | crude_rate_pct | expected | oe_ratio | reading |
|---|---|---|---|---|---|---|
| Central | 323 | 23 | 7.12 | 28.82 | 0.8 | Lower than expected |
| Island | 35 | 1 | 2.86 | 1.19 | 0.84 | Too few cases |
| North | 362 | 14 | 3.87 | 8.84 | 1.58 | Higher than expected |
| South | 330 | 18 | 5.45 | 16.5 | 1.09 | As expected |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
