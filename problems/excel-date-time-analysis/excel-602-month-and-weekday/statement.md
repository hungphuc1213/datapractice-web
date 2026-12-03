# Month Start and Weekday of Arrival

> Topic: **Date & Time Analysis** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. The revenue team groups arrivals by month and by day of the week.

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

- `month_start` = the **first** day of the check-in month: `DATE(YEAR(d), MONTH(d), 1)`.
- `weekday_no` uses `WEEKDAY(d, 2)`: **Monday = 1** … Sunday = 7.
- `day_type` = "Weekend" for Saturday and Sunday only (`>= 6`).

## Output

Answer table (range A1:D16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | `booking_id` of the same row of `bookings` |
| 2 | `month_start` | First day of the check-in month |
| 3 | `weekday_no` | Day of week of check_in, Monday = 1 … Sunday = 7 |
| 4 | `day_type` | "Weekend" (Saturday, Sunday) or "Weekday" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| booking_id | month_start | weekday_no | day_type |
|---|---|---|---|
| 24011 | 2026-01-01 | 3 | Weekday |
| 24012 | 2026-07-01 | 7 | Weekend |
| 24013 | 2026-06-01 | 3 | Weekday |
| 24014 | 2026-03-01 | 2 | Weekday |
| 24015 | 2026-07-01 | 3 | Weekday |
| 24016 | 2026-10-01 | 1 | Weekday |
| 24017 | 2026-11-01 | 2 | Weekday |
| 24018 | 2026-07-01 | 2 | Weekday |
| 24019 | 2026-01-01 | 2 | Weekday |
| 24020 | 2026-11-01 | 7 | Weekend |
| 24021 | 2026-02-01 | 7 | Weekend |
| 24022 | 2026-03-01 | 1 | Weekday |
| 24023 | 2026-05-01 | 1 | Weekday |
| 24024 | 2026-03-01 | 1 | Weekday |
| 24025 | 2026-12-01 | 5 | Weekday |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `DATE`, `WEEKDAY` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
