# Bayes: How Often Is a Fraud Alert Right?

> Topic: **Probability Basics** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **PayLink**, a (fictional) e-wallet. Vendors advertise '99% accurate' fraud models. The risk team must know how many alerts their agents will review, and how many of those are real fraud.

## Data

**`alert_models`**

| Column | Type | Description |
|---|---|---|
| `model` | str | Fraud-detection model |
| `fraud_rate` | float | Share of transactions that are fraud (base rate) |
| `sensitivity` | float | P(alert | fraud) |
| `false_positive_rate` | float | P(alert | not fraud) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(alert_models):
    ...
```

## Requirements

- One row per model.
- `alert_rate_pct` = P(alert) × 100 = (sensitivity × fraud_rate + false_positive_rate × (1 − fraud_rate)) × 100, **3 decimals**.
- `precision_pct` = P(fraud | alert) × 100 by Bayes' rule = sensitivity × fraud_rate / P(alert) × 100, **2 decimals**.
- `alerts_per_10k` = expected alerts per 10,000 transactions, **1 decimal**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `model` | Model |
| 2 | `alert_rate_pct` | Share of transactions flagged (%) |
| 3 | `precision_pct` | Share of alerts that are real fraud (%) |
| 4 | `alerts_per_10k` | Alerts per 10,000 transactions |

**Sorting:** `precision_pct` high → low, then `model` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| model | alert_rate_pct | precision_pct | alerts_per_10k |
|---|---|---|---|
| ML Basic | 2.415 | 17.6 | 241.5 |
| RuleSet v1 | 1.196 | 16.56 | 119.6 |
| RuleSet v2 | 5.075 | 1.58 | 507.5 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
