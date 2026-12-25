# Testing a Higher Price

> Topic: **Growth Economics and Pricing** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Version B shows a higher price. Fewer visitors buy, which is no surprise. The question is whether a visitor brings more money, and whether the difference could be luck.

## Data

**`price_tests`**

| Column | Type | Description |
|---|---|---|
| `product` | str | Product |
| `variant` | str | `A` = old price, `B` = new price |
| `price` | int | Monthly price (thousand VND) |
| `visitors` | int | Visitors |
| `buyers` | int | Buyers |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(price_tests):
    ...
```

## Requirements

- Revenue per visitor (`rpv`) = buyers / visitors × price.
- `difference` = rpv of B − rpv of A.
- 95% interval: difference ± 1.96 × √(SE²_A + SE²_B) with SE² = price² × p × (1 − p) / visitors and p = buyers / visitors.
- `decision`: `low` above 0 → `Use the new price`; `high` below 0 → `Keep the old price`; otherwise `Not clear yet`. All numbers with 3 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product` | Product |
| 2 | `rpv_a` | Revenue per visitor, old price |
| 3 | `rpv_b` | Revenue per visitor, new price |
| 4 | `difference` | B − A |
| 5 | `low` | Lower end of the interval |
| 6 | `high` | Upper end of the interval |
| 7 | `decision` | Decision |

**Sorting:** `product`. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| product | rpv_a | rpv_b | difference | low | high | decision |
|---|---|---|---|---|---|---|
| Add-on | 1.167 | 1.645 | 0.478 | 0.311 | 0.644 | Use the new price |
| Business plan | 7.482 | 5.509 | -1.973 | -3.25 | -0.695 | Keep the old price |
| Starter plan | 3.998 | 4.023 | 0.025 | -0.374 | 0.424 | Not clear yet |
| Team plan | 6.501 | 7.288 | 0.787 | -0.084 | 1.659 | Not clear yet |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
