# Quartiles, IQR and Tukey Fences by City

> Topic: **Spread & Outliers** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ZipRide**, a (fictional) same-day delivery service. Before building an outlier alert, the ops lead wants the box-plot numbers of each city written down.

## Data

**`deliveries`**

| Column | Type | Description |
|---|---|---|
| `parcel_id` | int | Parcel |
| `city` | str | City |
| `minutes` | int | Delivery time in minutes |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(deliveries):
    ...
```

## Requirements

- One row per `city`.
- `q1`, `q3` = 25th and 75th percentiles of `minutes` with pandas' default (linear) method, **2 decimals**.
- `iqr` = q3 − q1; `lower_fence` = q1 − 1.5 × iqr; `upper_fence` = q3 + 1.5 × iqr (all **2 decimals**, from unrounded values).
- `outliers` = number of parcels strictly below the lower fence or strictly above the upper fence.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | City |
| 2 | `q1` | 25th percentile |
| 3 | `q3` | 75th percentile |
| 4 | `iqr` | Interquartile range |
| 5 | `lower_fence` | Q1 − 1.5 IQR |
| 6 | `upper_fence` | Q3 + 1.5 IQR |
| 7 | `outliers` | Parcels outside the fences |

**Sorting:** `city` A → Z. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| city | q1 | q3 | iqr | lower_fence | upper_fence | outliers |
|---|---|---|---|---|---|---|
| HCMC | 36 | 41 | 5 | 28.5 | 48.5 | 2 |
| Hanoi | 26.75 | 39.25 | 12.5 | 8 | 58 | 2 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
