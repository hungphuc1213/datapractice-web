# Billed Is Not Earned

> Topic: **Subscription Revenue and MRR** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. In January several customers paid for a whole year and the sales chart shot up. Accounting only recognises one twelfth per month. Build the table that explains the difference.

## Data

**`invoices`**

| Column | Type | Description |
|---|---|---|
| `invoice_id` | str | Invoice |
| `period_start` | datetime64 | First day of the period paid for, also the billing date |
| `months_covered` | int | 1, 3 or 12 months |
| `amount` | int | Invoice amount (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(invoices):
    ...
```

## Requirements

- One row for each month from January to June 2026.
- `billed` = amount of the invoices that start in this month.
- `revenue` = Σ `amount` / `months_covered` of every invoice that covers this month, including invoices from 2025.
- `deferred_end` = part of all invoices billed so far that belongs to **later** months. All amounts with 0 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | First day of the month |
| 2 | `billed` | Billed in the month |
| 3 | `revenue` | Revenue of the month |
| 4 | `deferred_end` | Deferred revenue at the end of the month |

**Sorting:** `month`. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| month | billed | revenue | deferred_end |
|---|---|---|---|
| 2026-01-01 | 22440 | 9420 | 23100 |
| 2026-02-01 | 6180 | 10080 | 19200 |
| 2026-03-01 | 50400 | 10800 | 58800 |
| 2026-04-01 | 1980 | 8940 | 51840 |
| 2026-05-01 | 37500 | 14640 | 74700 |
| 2026-06-01 | 4560 | 13320 | 65940 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
