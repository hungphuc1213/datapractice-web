# Patients Who Did Not Come

> Course: **Healthcare Analytics** · Topic: **Appointments and Waiting Time** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. A doctor waits, the patient does not come, and nobody else gets the slot. A patient who cancels in time is different: the slot can be given away.

## Data

**`appointments`**

| Column | Type | Description |
|---|---|---|
| `appointment_id` | INTEGER | appointment |
| `department` | TEXT | department |
| `appointment_date` | DATE | day in June 2026 |
| `status` | TEXT | 'done', 'no_show' or 'cancelled' (cancelled in time) |
| `fee` | INTEGER | consultation fee (thousand VND) |

## Requirements

- `expected_visits` = appointments that were **not** cancelled.
- `no_show_pct` = no-shows / expected visits × 100, 1 decimal.
- `lost_fees` = fees of the no-shows (0 when there are none).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `department` | department |
| 2 | `expected_visits` | visits the doctor prepared for |
| 3 | `no_shows` | patients who did not come |
| 4 | `no_show_pct` | no-show rate |
| 5 | `lost_fees` | fees lost (thousand VND) |

**Sorting:** By `no_show_pct` from high to low, then `department`.

## Example output on the sample data (4/4 rows)

| department | expected_visits | no_shows | no_show_pct | lost_fees |
|---|---|---|---|---|
| Dermatology | 21 | 10 | 47.6 | 3570 |
| Pediatrics | 20 | 5 | 25 | 1580 |
| Cardiology | 22 | 4 | 18.2 | 1340 |
| Orthopedics | 25 | 3 | 12 | 1070 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
