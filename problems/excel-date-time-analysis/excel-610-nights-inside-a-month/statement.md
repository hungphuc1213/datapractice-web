# Nights Inside a Month (Case Study)

> Topic: **Date & Time Analysis** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), which is what makes the date maths below possible. The report date is fixed in `settings!A2`. The monthly P&L counts only the nights that fall **inside** the month of `settings!C2` (August 2026); stays can start in July or end in September.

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

- The counted period starts at the **later** of `check_in` and the 1st of the month: `MAX(check_in, settings!$C$2)`.
- It ends at the **earlier** of `check_out` and the 1st of the next month: `MIN(check_out, EOMONTH(settings!$C$2,0)+1)`.
- A stay outside the month gives **0**, never a negative number: `MAX(0, end − start)`.

## Output

Answer table (range A1:C16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | `booking_id` of the same row of `bookings` |
| 2 | `nights_in_month` | Nights of the stay that fall inside the month of settings!C2 |
| 3 | `revenue_in_month` | nights_in_month × nightly_rate |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| booking_id | nights_in_month | revenue_in_month |
|---|---|---|
| 27706 | 2 | 368.16 |
| 27707 | 5 | 460.35 |
| 27708 | 4 | 285.08 |
| 27709 | 1 | 171.82 |
| 27710 | 2 | 401.12 |
| 27711 | 5 | 607.45 |
| 27712 | 4 | 526.08 |
| 27713 | 1 | 121.57 |
| 27714 | 3 | 284.73 |
| 27715 | 4 | 229.48 |
| 27716 | 2 | 137.62 |
| 27717 | 3 | 230.85 |
| 27718 | 5 | 279.95 |
| 27719 | 2 | 105.26 |
| 27720 | 1 | 121.76 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `MAX`, `MIN`, `EOMONTH` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
