# Rooms Occupied on a Date

> Topic: **Date & Time Analysis** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. A guest occupies a room on the night of date D when `check_in` <= D < `check_out`.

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

## Answer sheet

Fill the highlighted cells **B2:B5** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- The guest has arrived: `check_in` **<=** D (`"<="&$A2`; arriving that day counts).
- The guest has not left: `check_out` **>** D (the departure day is not a night).
- Only `status` = "Confirmed" counts.

## Output

Answer table (range A1:B5), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `night_of` | Night analysed (already filled in: the Saturdays of July 2026) |
| 2 | `rooms_occupied` | Confirmed bookings in the hotel that night |

**Row order:** One row per label of column A (already filled in).

## Example output on the sample data (4/4 rows)

| night_of | rooms_occupied |
|---|---|
| 2026-07-04 | 1 |
| 2026-07-11 | 3 |
| 2026-07-18 | 0 |
| 2026-07-25 | 1 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `COUNTIFS` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
