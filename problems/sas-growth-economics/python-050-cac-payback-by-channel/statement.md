# Which Channel Pays Itself Back?

> Topic: **Growth Economics and Pricing** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. The growth team has money for one more channel. Compare what a customer costs, how soon the cost comes back and what the customer is worth.

## Data

**`channels`**

| Column | Type | Description |
|---|---|---|
| `channel` | str | Channel |
| `spend` | int | Sales and marketing cost (thousand VND) |
| `new_customers` | int | New paying customers |
| `arpa` | float | Average MRR per account (thousand VND), empty without customers |
| `gross_margin_pct` | int | Gross margin in % |
| `monthly_churn_pct` | float | Customers lost per month in %, empty without customers |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(channels):
    ...
```

## Requirements

- `cac` = spend / new customers, `NaN` when there are none.
- `payback_months` = CAC / (ARPA × gross margin). `ltv` = ARPA × gross margin / monthly churn. `ltv_cac` = LTV / CAC.
- `advice`: no customers → `No customers yet`; LTV/CAC ≥ 3 **and** payback ≤ 12 months → `Invest more`; LTV/CAC < 1 → `Stop`; otherwise `Improve first`. Use unrounded values.
- Round `cac` and `ltv` to 0 decimals, `payback_months` to 1, `ltv_cac` to 2.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel |
| 2 | `cac` | Cost per new customer |
| 3 | `payback_months` | Months until the cost is back |
| 4 | `ltv` | Lifetime value |
| 5 | `ltv_cac` | LTV / CAC |
| 6 | `advice` | Advice |

**Sorting:** `channel`. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| channel | cac | payback_months | ltv | ltv_cac | advice |
|---|---|---|---|---|---|
| Ads | 5416 | 16.3 | 5738 | 1.06 | Improve first |
| Events | 9122 | 14.3 | 33663 | 3.69 | Improve first |
| Partner | 3136 | 7.6 | 24279 | 7.74 | Invest more |
| Podcast |  |  |  |  | No customers yet |
| Search | 1837 | 5.5 | 9623 | 5.24 | Invest more |
| Webinar | 2338 | 6.2 | 11775 | 5.04 | Invest more |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
