# In Which Month Do Customers Leave?

> Course: **SaaS & Product Analytics** · Topic: **Retention & Churn** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Overall churn says nothing about timing. Some accounts are only two months old, so they cannot tell you anything about month five. Build a survival table that uses each account only as long as it was observed.

## Data

**`accounts`**

| Column | Type | Description |
|---|---|---|
| `account` | TEXT | customer account |
| `months_paid` | INTEGER | months paid so far (or until the account left) |
| `status` | TEXT | 'active' or 'churned' (left at the end of the last paid month) |

## Requirements

- One row for each month number from 1 to 6.
- `at_risk` = accounts that paid at least `month_no` months. `churned` = accounts that left at the end of exactly this month.
- `churn_pct` = churned / at risk × 100, 1 decimal.
- `survival_pct` = product of (1 − churned / at risk) from month 1 to this month × 100, 1 decimal. Multiply unrounded values.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month_no` | month of the subscription |
| 2 | `at_risk` | accounts observed in this month |
| 3 | `churned` | accounts that left |
| 4 | `churn_pct` | churn rate of the month |
| 5 | `survival_pct` | share that is still a customer |

**Sorting:** By `month_no`.

## Example output on the sample data (6/6 rows)

| month_no | at_risk | churned | churn_pct | survival_pct |
|---|---|---|---|---|
| 1 | 64 | 3 | 4.7 | 95.3 |
| 2 | 58 | 5 | 8.6 | 87.1 |
| 3 | 48 | 13 | 27.1 | 63.5 |
| 4 | 32 | 0 | 0 | 63.5 |
| 5 | 28 | 1 | 3.6 | 61.2 |
| 6 | 16 | 1 | 6.3 | 57.4 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
