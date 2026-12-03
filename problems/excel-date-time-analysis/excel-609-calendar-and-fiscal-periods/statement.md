# Calendar and Fiscal Periods

> Topic: **Date & Time Analysis** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. The owner's fiscal year runs from 1 April to 31 March and is named by the year it ends (April 2026 - March 2027 = 2027).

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

- `cal_quarter` = `ROUNDUP(MONTH(d)/3, 0)` (March = 1, April = 2).
- `fiscal_year`: April-December belong to the **next** calendar year's fiscal year: `YEAR(EDATE(d, 9))`.
- `fiscal_quarter`: shift the date **back** 3 months, then take the calendar quarter: `ROUNDUP(MONTH(EDATE(d,-3))/3,0)`.

## Output

Answer table (range A1:D16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | `booking_id` of the same row of `bookings` |
| 2 | `cal_quarter` | Calendar quarter of check_in (1-4) |
| 3 | `fiscal_year` | Fiscal year (April-March), named by the year it ends |
| 4 | `fiscal_quarter` | Fiscal quarter: April-June = 1 … January-March = 4 |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| booking_id | cal_quarter | fiscal_year | fiscal_quarter |
|---|---|---|---|
| 23582 | 3 | 2027 | 2 |
| 23583 | 2 | 2027 | 1 |
| 23584 | 4 | 2027 | 3 |
| 23585 | 2 | 2027 | 1 |
| 23586 | 4 | 2027 | 3 |
| 23587 | 3 | 2027 | 2 |
| 23588 | 2 | 2027 | 1 |
| 23589 | 1 | 2027 | 4 |
| 23590 | 2 | 2027 | 1 |
| 23591 | 3 | 2027 | 2 |
| 23592 | 3 | 2027 | 2 |
| 23593 | 4 | 2027 | 3 |
| 23594 | 3 | 2027 | 2 |
| 23595 | 1 | 2026 | 4 |
| 23596 | 2 | 2027 | 1 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUNDUP`, `EDATE` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
