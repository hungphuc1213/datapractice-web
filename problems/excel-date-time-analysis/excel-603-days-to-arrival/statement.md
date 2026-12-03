# Days to Arrival

> Topic: **Date & Time Analysis** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. Housekeeping plans the week ahead from the report date.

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

- `days_to_checkin` = `check_in` − `settings!$A$2` (absolute: the same report date on every row; never `TODAY()`).
- "This week" = 0 to **7** days ahead, 7 included.
- Negative values are "Past": test `< 0` **first**.

## Output

Answer table (range A1:C16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | `booking_id` of the same row of `bookings` |
| 2 | `days_to_checkin` | check_in − report_date |
| 3 | `bucket` | "Past", "This week" (0-7 days) or "Later" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| booking_id | days_to_checkin | bucket |
|---|---|---|
| 27129 | 32 | Later |
| 27130 | 26 | Later |
| 27131 | 16 | Later |
| 27132 | 13 | Later |
| 27133 | 29 | Later |
| 27134 | 39 | Later |
| 27135 | 31 | Later |
| 27136 | 29 | Later |
| 27137 | 19 | Later |
| 27138 | 33 | Later |
| 27139 | 16 | Later |
| 27140 | 2 | This week |
| 27141 | 32 | Later |
| 27142 | 25 | Later |
| 27143 | 28 | Later |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
