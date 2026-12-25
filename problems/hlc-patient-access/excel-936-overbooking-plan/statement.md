# How Many Extra Appointments?

> Topic: **Appointments and Waiting Time** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. Reminders are already sent, and some patients still do not come. The clinics want to accept a few more bookings without filling the corridor.

## Data

**Sheet `clinics`** — 6 clinics in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `clinic` | text | Clinic |
| B | `slots` | number (integer) | Slots per day |
| C | `booked_90d` | number (integer) | Appointments in the last 90 days (without cancelled) |
| D | `missed_90d` | number (integer) | Patients who did not come |
| E | `fee` | number (integer) | Fee per visit (thousand VND) |

## Answer sheet

Fill the highlighted cells **A2:F7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `clinics`; `clinic` is a reference to `clinics!A2`, `clinics!A3`…

## Requirements

- `extra_bookings`: bookings = slots / (1 − no-show rate), rounded **down**, minus the slots. The expected number of patients must not be above the slots.
- Extra patients miss appointments as often as the others, so do not simply add the empty slots.
- `fees_recovered` = extra bookings × (1 − no-show rate) × fee.

## Output

Answer table (range A1:F7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `clinic` | Clinic |
| 2 | `no_show_rate` | missed ÷ appointments, 4 decimals |
| 3 | `empty_slots` | empty slots per day without overbooking, 1 decimal |
| 4 | `extra_bookings` | extra bookings per day, whole number |
| 5 | `expected_patients` | patients expected per day, 1 decimal |
| 6 | `fees_recovered` | extra fees per day, 0 decimals |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| clinic | no_show_rate | empty_slots | extra_bookings | expected_patients | fees_recovered |
|---|---|---|---|---|---|
| Cardiology | 0.0625 | 2.8 | 3 | 45 | 478 |
| Dermatology | 0.246 | 11.1 | 14 | 44.5 | 4645 |
| Eye clinic | 0.1685 | 4.9 | 5 | 28.3 | 665 |
| Orthopedics | 0.1287 | 5.4 | 6 | 41.8 | 2562 |
| Pediatrics | 0.0304 | 1.5 | 1 | 47.5 | 339 |
| ENT | 0.1931 | 4.4 | 5 | 22.6 | 767 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `ROUNDDOWN` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
