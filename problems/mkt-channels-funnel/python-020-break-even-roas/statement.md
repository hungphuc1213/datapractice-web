# ROAS Is Not Profit

> Topic: **Channels and Funnel** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. The outlet ads have a ROAS above 5 and the team wants to double them. The products in the outlet have a margin of 12%.

## Data

**`campaigns`**

| Column | Type | Description |
|---|---|---|
| `campaign` | str | Campaign |
| `spend` | int | Advertising cost (VND) |
| `revenue` | int | Revenue (VND) |
| `margin_pct` | int | Margin of the products before advertising, in % |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(campaigns):
    ...
```

## Requirements

- `roas` = revenue / spend and `break_even_roas` = 100 / `margin_pct`, 2 decimals.
- `profit` = revenue × margin − spend, 0 decimals.
- `decision` = `Scale` when the profit is above 0, otherwise `Fix or stop`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `campaign` | Campaign |
| 2 | `roas` | Return on ad spend |
| 3 | `break_even_roas` | ROAS needed |
| 4 | `profit` | Profit after ads |
| 5 | `decision` | Scale or Fix or stop |

**Sorting:** `profit` descending. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| campaign | roas | break_even_roas | profit | decision |
|---|---|---|---|---|
| Newsletter | 9.68 | 2.5 | 158068684 | Scale |
| Search | 4.56 | 3.33 | 20974284 | Scale |
| Influencer | 2.62 | 2.22 | 6123210 | Scale |
| Video | 2.27 | 3.33 | -10860937 | Fix or stop |
| Outlet ads | 4.99 | 8.33 | -13639944 | Fix or stop |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
