# Choosing a Fraud Threshold

> Topic: **Payments and Fraud** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. A model gives each payment a risk score from 0 to 100. A low threshold catches more fraud but creates more manual reviews. The head of payments asks which threshold costs the least.

## Data

**`payments`**

| Column | Type | Description |
|---|---|---|
| `payment_id` | int | Payment |
| `risk_score` | int | Model score, 0 to 100 |
| `amount` | int | Amount (VND) |
| `is_fraud` | int | 1 = confirmed fraud |

**`settings`**

| Column | Type | Description |
|---|---|---|
| `review_cost` | int | Cost of one manual review (VND, one row) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(payments, settings):
    ...
```

## Requirements

- Test the thresholds **50, 70 and 90**. A payment is an alert when `risk_score` ≥ threshold.
- `precision_pct` = fraud among alerts; `recall_pct` = fraud caught among all fraud; 2 decimals.
- `missed_fraud` = amount of the fraud without an alert.
- `total_cost` = `missed_fraud` + `review_cost` × number of alerts (every alert is reviewed, good or bad).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `threshold` | Threshold |
| 2 | `alerts` | Payments to review |
| 3 | `precision_pct` | Precision (%) |
| 4 | `recall_pct` | Recall (%) |
| 5 | `missed_fraud` | Fraud amount missed (VND) |
| 6 | `total_cost` | Total cost (VND) |

**Sorting:** `threshold` ascending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| threshold | alerts | precision_pct | recall_pct | missed_fraud | total_cost |
|---|---|---|---|---|---|
| 50 | 42 | 33.33 | 100 | 0 | 2940000 |
| 70 | 23 | 30.43 | 50 | 17100000 | 18710000 |
| 90 | 4 | 75 | 21.43 | 36200000 | 36480000 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
