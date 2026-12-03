# Arrival Date and Time

> Topic: **Date & Time Analysis** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. A timestamp is a date number plus a fraction of a day (0.5 = 12:00). Check-in opens at 14:00 and the night desk starts at 22:00.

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

- `arrival_date` = the date without the time: `INT(arrival_at)` (round down, never to the nearest day).
- `arrival_hour` = the whole hour, `HOUR(arrival_at)` (14:30 -> 14).
- `slot`: hour **>= 22** -> "Night", hour < 14 -> "Early", else "Standard".

## Output

Answer table (range A1:D16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | `booking_id` of the same row of `bookings` |
| 2 | `arrival_date` | Date part of arrival_at |
| 3 | `arrival_hour` | Hour of arrival_at (0-23) |
| 4 | `slot` | "Early" (before 14:00), "Night" (22:00 or later) or "Standard" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| booking_id | arrival_date | arrival_hour | slot |
|---|---|---|---|
| 24427 | 2026-09-04 | 12 | Early |
| 24428 | 2026-08-19 | 19 | Standard |
| 24429 | 2026-07-03 | 18 | Standard |
| 24430 | 2026-07-19 | 17 | Standard |
| 24431 | 2026-08-06 | 12 | Early |
| 24432 | 2026-08-28 | 18 | Standard |
| 24433 | 2026-08-27 | 13 | Early |
| 24434 | 2026-07-01 | 18 | Standard |
| 24435 | 2026-08-10 | 16 | Standard |
| 24436 | 2026-07-22 | 13 | Early |
| 24437 | 2026-07-04 | 18 | Standard |
| 24438 | 2026-07-02 | 13 | Early |
| 24439 | 2026-07-26 | 15 | Standard |
| 24440 | 2026-07-12 | 19 | Standard |
| 24441 | 2026-08-28 | 18 | Standard |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `INT`, `HOUR` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
