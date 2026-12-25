# CAC, LTV and Payback

> Topic: **How Online Retail Makes Money** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. A new customer is an investment: Lumo Mart pays today and earns it back over the following months. Compare four channels six months after the January cohort was acquired.

## Data

**`channels`**

| Column | Type | Description |
|---|---|---|
| `channel` | str | Channel |
| `marketing_cost` | int | Cost of the January campaign (VND) |
| `new_customers` | int | Customers acquired |

**`monthly_margin`**

| Column | Type | Description |
|---|---|---|
| `channel` | str | Channel |
| `month_no` | int | 1 to 6, months after acquisition (rows are not sorted) |
| `contribution` | int | Contribution margin of the whole cohort that month (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(channels, monthly_margin):
    ...
```

## Requirements

- `cac` = `marketing_cost` / `new_customers`, 0 decimals.
- `ltv_6m` = contribution of the six months / `new_customers`, 0 decimals; `ltv_to_cac` = six-month contribution / `marketing_cost`, 2 decimals.
- `payback_month` = first month in which the **cumulative** contribution reaches `marketing_cost`; `NaN` when it does not happen within 6 months.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel |
| 2 | `cac` | Cost per new customer |
| 3 | `ltv_6m` | Six-month value per customer |
| 4 | `ltv_to_cac` | Return on the investment |
| 5 | `payback_month` | Month the money is back |

**Sorting:** `channel` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| channel | cac | ltv_6m | ltv_to_cac | payback_month |
|---|---|---|---|---|
| Ads | 179000 | 346798 | 1.94 | 3 |
| Affiliate | 121000 | 303087 | 2.5 | 2 |
| Referral | 40000 | 243838 | 6.1 | 1 |
| TV | 209000 | 16437 | 0.08 |  |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
