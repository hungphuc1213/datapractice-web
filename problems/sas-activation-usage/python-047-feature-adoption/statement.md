# Feature Adoption, Measured Fairly

> Topic: **Activation and Product Usage** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Automation is used by few customers, so someone wants to remove it. But only the Business plan includes it. Measure each feature among the accounts that are allowed to use it.

## Data

**`accounts`**

| Column | Type | Description |
|---|---|---|
| `account` | str | Account |
| `plan` | str | Plan |

**`plan_features`**

| Column | Type | Description |
|---|---|---|
| `plan` | str | Plan |
| `feature` | str | Feature included in the plan |

**`usage`**

| Column | Type | Description |
|---|---|---|
| `account` | str | Account |
| `feature` | str | Feature |
| `used_on` | datetime64 | Day in June 2026 (a day can appear twice) |
| `times` | int | Number of uses |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(accounts, plan_features, usage):
    ...
```

## Requirements

- `eligible` = accounts whose plan includes the feature. `adopters` = eligible accounts that used it at least once. Trials of a feature outside the plan do not count.
- `adoption_pct` = adopters / eligible × 100, 1 decimal.
- `avg_days_used` = average number of **different days** per adopter, 2 decimals.
- `regular_pct` = accounts with at least 3 different days / eligible × 100, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `feature` | Feature |
| 2 | `eligible` | Accounts that can use it |
| 3 | `adopters` | Accounts that did |
| 4 | `adoption_pct` | Adoption rate |
| 5 | `avg_days_used` | Days per adopter |
| 6 | `regular_pct` | Regular users |

**Sorting:** `adoption_pct` descending, then `feature`. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| feature | eligible | adopters | adoption_pct | avg_days_used | regular_pct |
|---|---|---|---|---|---|
| Board | 38 | 34 | 89.5 | 3.09 | 55.3 |
| Automation | 6 | 3 | 50 | 4.33 | 50 |
| Calendar | 24 | 10 | 41.7 | 2.7 | 16.7 |
| Reports | 24 | 10 | 41.7 | 3.2 | 25 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
