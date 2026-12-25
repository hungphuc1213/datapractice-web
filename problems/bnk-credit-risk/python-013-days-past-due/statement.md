# Computing Days Past Due

> Topic: **Credit Risk and Loan Quality** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. DPD does not come ready-made. It must be derived from the repayment schedule and the payments, where each payment first covers the oldest unpaid instalment.

## Data

**`schedule`**

| Column | Type | Description |
|---|---|---|
| `loan_id` | int | Loan |
| `instalment_no` | int | 1 to 5 |
| `due_date` | datetime64 | Due day |
| `amount_due` | int | Amount of the instalment (VND) |

**`payments`**

| Column | Type | Description |
|---|---|---|
| `loan_id` | int | Loan |
| `paid_date` | datetime64 | Payment day, all before 30 June 2026 |
| `amount` | int | Amount paid; can cover part of an instalment or several (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(schedule, payments):
    ...
```

## Requirements

- As of **30 June 2026**, all five instalments are due. Payments cover the oldest instalment first.
- `overdue_amount` = total due − total paid (0 when fully paid). A loan may have no payment at all.
- `dpd` = days from the due date of the **oldest instalment not fully covered** to 30 June; 0 when nothing is overdue. `risk_group`: `current` (0), `1-30`, `31-90`, `90+`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `loan_id` | Loan |
| 2 | `overdue_amount` | Amount overdue (VND) |
| 3 | `dpd` | Days past due |
| 4 | `risk_group` | Risk group |

**Sorting:** `dpd` descending, then `loan_id` ascending. **Row order is checked.**

## Example output on the sample data (10/12 rows)

| loan_id | overdue_amount | dpd | risk_group |
|---|---|---|---|
| 2 | 13500000 | 149 | 90+ |
| 6 | 9200000 | 113 | 90+ |
| 4 | 5400000 | 80 | 31-90 |
| 11 | 6250000 | 69 | 31-90 |
| 10 | 2200000 | 43 | 31-90 |
| 3 | 5550000 | 40 | 31-90 |
| 9 | 4800000 | 40 | 31-90 |
| 5 | 4200000 | 38 | 31-90 |
| 7 | 4000000 | 20 | 1-30 |
| 8 | 2000000 | 13 | 1-30 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
