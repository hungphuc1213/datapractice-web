# Working Days to Prepare

> Topic: **Date & Time Analysis** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. Group bookings need office work before arrival. The office is closed at weekends and on the days of the `holidays` sheet.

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

**Sheet `holidays`** — 5 days off in rows 2-6

| Column | Name | Type | Description |
|---|---|---|---|
| A | `holiday` | date | Day off (hotel office closed) |
| B | `name` | text | Name |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `report_date` | date | Date of the report (use it instead of TODAY()) |
| B | `cancel_days` | number (integer) | Free cancellation until this many days before check-in |
| C | `month_start` | date | First day of the month analysed |

## Answer sheet

Fill the highlighted cells **A2:B16** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per booking, in the order of the `bookings` sheet (Answer row 2 = `bookings` row 2); `booking_id` is a reference to `bookings!A2`, `bookings!A3`…

## Requirements

- Count **working** days (Monday-Friday) with `NETWORKDAYS(start, end, holidays)`, both ends included.
- Exclude the days off listed in `holidays!A2:A6` (3rd argument).
- The holiday range is **absolute** (`holidays!$A$2:$A$6`).

## Output

Answer table (range A1:B16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | `booking_id` of the same row of `bookings` |
| 2 | `working_days` | Working days from booked_on to check_in (both included), weekends and holidays excluded |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| booking_id | working_days |
|---|---|
| 25571 | 9 |
| 25572 | 14 |
| 25573 | 10 |
| 25574 | 28 |
| 25575 | 18 |
| 25576 | 19 |
| 25577 | 24 |
| 25578 | 18 |
| 25579 | 10 |
| 25580 | 18 |
| 25581 | 26 |
| 25582 | 10 |
| 25583 | 14 |
| 25584 | 9 |
| 25585 | 9 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `NETWORKDAYS` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
