# Flag Unusual Revenue Days with z-scores per Store

> Topic: **Spread & Outliers** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **MartGo** (fictional). Stores differ a lot in size, so one fixed threshold flags every day of the big stores. Measure how unusual a day is **relative to its own store**.

## Data

**`daily_revenue`**

| Column | Type | Description |
|---|---|---|
| `store` | str | Store |
| `date` | datetime64 | Day |
| `revenue_m` | float | Revenue (million VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(daily_revenue):
    ...
```

## Requirements

- For each store compute the mean and the sample SD (`ddof=1`) of `revenue_m`.
- `z` = (revenue_m − store mean) / store SD.
- Return only the days with **|z| > 2**, with `z` rounded to **2 decimals**.
- `direction` = `'high'` if z > 0, else `'low'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | Store |
| 2 | `date` | Day |
| 3 | `revenue_m` | Revenue |
| 4 | `z` | z-score within the store |
| 5 | `direction` | 'high' or 'low' |

**Sorting:** `store` A → Z, then `date` ascending. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| store | date | revenue_m | z | direction |
|---|---|---|---|---|
| D1 | 2026-05-11 | 126.4 | 2.91 | high |
| D3 | 2026-05-04 | 78.4 | 3.24 | high |
| D7 | 2026-05-03 | 29.2 | -2.43 | low |
| D7 | 2026-05-20 | 84.8 | 2.91 | high |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
