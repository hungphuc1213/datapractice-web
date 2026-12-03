# Cancellation Deadline and Invoice Due Date

> Topic: **Date & Time Analysis** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. Corporate guests can cancel for free until `cancel_days` days before arrival and pay their invoice at the end of the month after their stay.

## Data

**Sheet `bookings`** — 15 bookings in rows 2-16 on every test

| Column | Name | Type | Description |
|---|---|---|---|
| A | `booking_id` | number (integer) | Booking ID |
| B | `booked_on` | date | Date the booking was made |
| C | `check_in` | date | Arrival date |
| D | `check_out` | date | Departure date (the guest does not sleep that night) |
| E | `nightly_rate` | number (2 decimals) | Price of one night (USD) |
| F | `status` | text | Confirmed or Cancelled |
| G | `arrival_at` | date and time | Date and time the guest arrived at the desk |
| H | `member_since` | date | Date the guest joined the loyalty club |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `report_date` | date | Date of the report (use it instead of TODAY()) |
| B | `cancel_days` | number (integer) | Free cancellation until this many days before check-in |
| C | `month_start` | date | First day of the month analysed |

## Answer sheet

Fill the highlighted cells **A2:C16** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per booking, in the order of the `bookings` sheet (Answer row 2 = `bookings` row 2); `booking_id` is a reference to `bookings!A2`, `bookings!A3`…

## Requirements

- `cancel_deadline` = `check_in` − `settings!$B$2` days (before arrival).
- `invoice_due` = last day of the month **after** check-out: `EOMONTH(check_out, 1)`.
- The invoice month comes from **check_out**, not check_in.

## Output

Answer table (range A1:C16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | `booking_id` of the same row of `bookings` |
| 2 | `cancel_deadline` | check_in − cancel_days |
| 3 | `invoice_due` | Last day of the month after the check-out month |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| booking_id | cancel_deadline | invoice_due |
|---|---|---|
| 25411 | 2026-09-16 | 2026-10-31 |
| 25412 | 2026-09-04 | 2026-10-31 |
| 25413 | 2026-07-13 | 2026-08-31 |
| 25414 | 2026-08-05 | 2026-09-30 |
| 25415 | 2026-09-06 | 2026-10-31 |
| 25416 | 2026-09-01 | 2026-10-31 |
| 25417 | 2026-07-29 | 2026-09-30 |
| 25418 | 2026-07-24 | 2026-09-30 |
| 25419 | 2026-07-20 | 2026-08-31 |
| 25420 | 2026-08-30 | 2026-10-31 |
| 25421 | 2026-09-04 | 2026-10-31 |
| 25422 | 2026-08-20 | 2026-09-30 |
| 25423 | 2026-07-29 | 2026-09-30 |
| 25424 | 2026-09-14 | 2026-10-31 |
| 25425 | 2026-09-10 | 2026-10-31 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `EOMONTH` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
