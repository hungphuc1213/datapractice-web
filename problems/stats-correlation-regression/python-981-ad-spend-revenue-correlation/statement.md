# Pearson Correlation of Ad Spend and Revenue by Channel

> Topic: **Correlation & Linear Regression** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

**TrailNest** (fictional) wants to know on which channels revenue moves with ad spend. Compute the Pearson correlation for each channel and how much of the revenue variation it explains (r²).

## Data

**`weekly_marketing`**

| Column | Type | Description |
|---|---|---|
| `week` | datetime64 | Week start |
| `channel` | str | Ad channel |
| `ad_spend` | float | Ad spend that week (million VND) |
| `revenue` | float | Revenue attributed that week (million VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(weekly_marketing):
    ...
```

## Requirements

- One row per `channel` with the number of `weeks`.
- `pearson_r` = Pearson correlation between `ad_spend` and `revenue` within the channel; `r_squared` = r².
- Round both to **4 decimals** (r² from the unrounded r); sort by `pearson_r` from high to low.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel |
| 2 | `weeks` | Number of weeks |
| 3 | `pearson_r` | Pearson r, 4 decimals |
| 4 | `r_squared` | r², 4 decimals |

**Sorting:** `pearson_r` descending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| channel | weeks | pearson_r | r_squared |
|---|---|---|---|
| Google | 10 | 0.9727 | 0.9462 |
| Facebook | 10 | 0.5402 | 0.2918 |
| TikTok | 10 | 0.0253 | 0.0006 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
