# Loyalty Tenure and Tier

> Topic: **Date & Time Analysis** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. The loyalty tier depends on complete years of membership on the report date.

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

- `tenure_years` counts **complete** years: `DATEDIF(member_since, report_date, "Y")`.
- Tiers include their threshold: 5 years -> Platinum, 2 years -> Gold (`>=`).
- The report date is `settings!$A$2` (absolute).

## Output

Answer table (range A1:C16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | `booking_id` of the same row of `bookings` |
| 2 | `tenure_years` | Complete years from member_since to report_date |
| 3 | `tier` | "Platinum" (5+ years), "Gold" (2+ years) or "Member" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| booking_id | tenure_years | tier |
|---|---|---|
| 21692 | 7 | Platinum |
| 21693 | 4 | Gold |
| 21694 | 4 | Gold |
| 21695 | 2 | Gold |
| 21696 | 3 | Gold |
| 21697 | 3 | Gold |
| 21698 | 4 | Gold |
| 21699 | 3 | Gold |
| 21700 | 0 | Member |
| 21701 | 3 | Gold |
| 21702 | 8 | Platinum |
| 21703 | 7 | Platinum |
| 21704 | 3 | Gold |
| 21705 | 1 | Member |
| 21706 | 1 | Member |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `DATEDIF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
