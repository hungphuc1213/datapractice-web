# Booked Long Ago, Forgotten Today

> Topic: **Appointments and Waiting Time** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. The reception believes that patients forget appointments that were booked weeks ago. Check it, and see whether a reminder helps in every group.

## Data

**`appointments`**

| Column | Type | Description |
|---|---|---|
| `appointment_id` | int | Appointment |
| `booked_on` | datetime64 | Day of the booking |
| `visit_on` | datetime64 | Day of the visit |
| `reminder` | str | `yes` when a reminder was sent |
| `status` | str | `done`, `no_show` or `cancelled` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(appointments):
    ...
```

## Requirements

- Leave out cancelled appointments.
- Lead time = days from the booking to the visit. Groups: `1) 0-1 days`, `2) 2-7 days`, `3) 8-14 days`, `4) over 14 days`.
- `no_show_pct` = no-shows / visits × 100, for all visits and separately with and without a reminder. 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_group` | Lead time |
| 2 | `visits` | Expected visits |
| 3 | `no_show_pct` | No-show rate |
| 4 | `with_reminder_pct` | No-show rate with a reminder |
| 5 | `without_reminder_pct` | No-show rate without a reminder |

**Sorting:** `lead_group`. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| lead_group | visits | no_show_pct | with_reminder_pct | without_reminder_pct |
|---|---|---|---|---|
| 1) 0-1 days | 28 | 7.1 | 7.7 | 6.7 |
| 2) 2-7 days | 34 | 8.8 | 6.7 | 10.5 |
| 3) 8-14 days | 30 | 16.7 | 11.8 | 23.1 |
| 4) over 14 days | 35 | 22.9 | 20 | 26.7 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
