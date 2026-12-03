# Roll Out or Hold? A/B Decision with a Guardrail Metric

> Topic: **Applied A/B Testing** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

**PayLite** (fictional) wants an automatic recommendation for its experiment dashboard. A higher conversion rate is not enough: the refund rate is a **guardrail metric** that must not get worse by more than 10%.

## Data

**`ab_daily`**

| Column | Type | Description |
|---|---|---|
| `day` | datetime64 | Day |
| `variant` | str | `'A'` or `'B'` |
| `users` | int | Users exposed that day |
| `conversions` | int | Users who paid |
| `refunds` | int | Paid orders refunded later |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(ab_daily):
    ...
```

## Requirements

- Use totals over all days: `cr` = conversions / users, `refund_rate` = refunds / conversions, per variant.
- `z_stat` = pooled two-proportion z of the conversion rates of B vs A (as in the previous problem).
- `decision` = `'rollout'` only if z_stat > 1.96 **and** refund_rate_b ≤ 1.10 × refund_rate_a; otherwise `'hold'`.
- Round rates to **4** and z to **3** decimals. Return one row.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `cr_a` | Conversion rate of A, 4 decimals |
| 2 | `cr_b` | Conversion rate of B, 4 decimals |
| 3 | `z_stat` | Pooled z of B vs A, 3 decimals |
| 4 | `refund_rate_a` | Refunds / conversions of A, 4 decimals |
| 5 | `refund_rate_b` | Refunds / conversions of B, 4 decimals |
| 6 | `decision` | `'rollout'` or `'hold'` |

**Sorting:** one row. **Row order is checked.**

## Example output on the sample data (1/1 rows)

| cr_a | cr_b | z_stat | refund_rate_a | refund_rate_b | decision |
|---|---|---|---|---|---|
| 0.0413 | 0.0531 | 4.952 | 0.0599 | 0.1222 | hold |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
