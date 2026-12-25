# LTV to CAC by Channel

> Topic: **Retention and CRM** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. The cheapest customer is not always the best one. Compare what a customer costs with the contribution of the first twelve months.

## Data

**`channel_cost`**

| Column | Type | Description |
|---|---|---|
| `channel` | str | Channel |
| `acquisition_cost` | int | Cost of winning all its customers (VND) |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | int | Customer; everybody has an order in month 1 |
| `channel` | str | Channel of the customer |
| `month_no` | int | Month after the first purchase, 1 to 12 |
| `contribution` | int | Contribution of the order (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(channel_cost, orders):
    ...
```

## Requirements

- `cac` = acquisition cost / **customers**, `ltv_12m` = contribution of all 12 months / customers, 0 decimals.
- `ltv_to_cac` = total contribution / acquisition cost, 2 decimals.
- `paid_by_first_order` = `yes` when the contribution of month 1 alone covers the acquisition cost.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel |
| 2 | `customers` | Customers |
| 3 | `cac` | Cost per customer |
| 4 | `ltv_12m` | 12-month value |
| 5 | `ltv_to_cac` | Value / cost |
| 6 | `paid_by_first_order` | yes or no |

**Sorting:** `channel` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| channel | customers | cac | ltv_12m | ltv_to_cac | paid_by_first_order |
|---|---|---|---|---|---|
| Ads | 15 | 160000 | 268000 | 1.68 | no |
| Friends | 15 | 40000 | 405333 | 10.13 | yes |
| Marketplace | 18 | 90000 | 197222 | 2.19 | no |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
