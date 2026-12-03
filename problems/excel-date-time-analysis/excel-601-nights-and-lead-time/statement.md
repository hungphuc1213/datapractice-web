# Nights, Lead Time and Stay Revenue

> Topic: **Date & Time Analysis** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. Revenue management wants three basics per booking.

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

Fill the highlighted cells **A2:D16** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per booking, in the order of the `bookings` sheet (Answer row 2 = `bookings` row 2); `booking_id` is a reference to `bookings!A2`, `bookings!A3`…

## Requirements

- `nights` = `check_out` − `check_in` (a stay from the 3rd to the 5th is 2 nights).
- `lead_days` = `check_in` − `booked_on` (positive: how far ahead the guest booked).
- `stay_revenue` = `nights` × `nightly_rate`: reuse B2, or put the subtraction in parentheses.

## Output

Answer table (range A1:D16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | `booking_id` of the same row of `bookings` |
| 2 | `nights` | check_out − check_in |
| 3 | `lead_days` | Days between booking and arrival |
| 4 | `stay_revenue` | nights × nightly_rate |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| booking_id | nights | lead_days | stay_revenue |
|---|---|---|---|
| 27246 | 1 | 39 | 162.64 |
| 27247 | 2 | 23 | 259.42 |
| 27248 | 3 | 43 | 543.75 |
| 27249 | 5 | 30 | 822.85 |
| 27250 | 2 | 9 | 433.3 |
| 27251 | 1 | 5 | 97.37 |
| 27252 | 1 | 15 | 82.79 |
| 27253 | 4 | 21 | 197.32 |
| 27254 | 1 | 5 | 215.41 |
| 27255 | 6 | 2 | 1053.84 |
| 27256 | 6 | 40 | 585.96 |
| 27257 | 2 | 21 | 390.44 |
| 27258 | 5 | 20 | 426.9 |
| 27259 | 2 | 15 | 199.6 |
| 27260 | 5 | 42 | 1039.15 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
