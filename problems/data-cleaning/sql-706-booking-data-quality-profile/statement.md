# Data Quality Profile of Bookings

> Topic: **Data Cleaning in SQL** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. Before cleaning anything, the data-engineering lead wants a one-row health check of the booking export: how many rows there are and how many values are missing in each column.

## Data

**`bookings`**

| Column | Type | Description |
|---|---|---|
| `booking_id` | INTEGER | Booking ID (primary key, unique). IDs come from different sources, so a smaller ID does **not** mean an earlier booking |
| `guest_id` | INTEGER | Guest account ID, may be NULL (walk-in or agency booking without an account) |
| `guest_name` | TEXT | Guest name as typed: inconsistent letter case and spaces, may be NULL or blank |
| `nationality` | TEXT | Guest nationality as free text, e.g. `'Vietnam'`, `'Viet Nam'`, `'VN'`, `' vietnam '`, `'Korea, South'`, `'KR'`; may be NULL or blank |
| `hotel_id` | INTEGER | Hotel (FK → `hotels.hotel_id`), may be NULL or point to a hotel that does not exist |
| `booking_status` | TEXT | Status as free text, e.g. `'Confirmed'`, `'CONFIRMED '`, `'confirm'`, `'cancelled'`, `'no show'`; may be NULL or blank |
| `nightly_rate` | INTEGER | Price per night in USD; `0` = free night (voucher); may be negative (system error) or NULL |
| `check_in` | TEXT | Check-in date stored as **text** in mixed formats, e.g. `'2025-03-07'`, `'07/03/2025'`, `'2025.03.07'`, `'7 Mar 2025'`; may be invalid (`'TBD'`, `'2025-02-30'`), NULL or blank |
| `created_at` | TIMESTAMP | When the record reached the system (never NULL); two records can have the same value |

## Requirements

- Return **one row** with the total number of rows and the number of missing values per column.
- For the TEXT columns `guest_name`, `nationality`, `booking_status` and `check_in`, a value is **missing** when it is NULL **or blank**. A text value is **blank** when it is an empty string or contains only space characters. `NULLIF(TRIM(x), '')` turns blank values into NULL, so `NULLIF(TRIM(x), '') IS NULL` is true for NULL **and** blank values.
- For the INTEGER columns `guest_id` and `nightly_rate`, a value is missing when it is NULL. (A negative rate is wrong, but it is **not** missing.)
- An invalid but non-blank text such as `'TBD'` or `'N/A'` is **not** missing.
- A column can be missing in every row; the query must still work.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `total_rows` | Number of rows in `bookings` |
| 2 | `missing_guest_id` | NULL `guest_id` |
| 3 | `missing_guest_name` | NULL or blank `guest_name` |
| 4 | `missing_nationality` | NULL or blank `nationality` |
| 5 | `missing_booking_status` | NULL or blank `booking_status` |
| 6 | `missing_nightly_rate` | NULL `nightly_rate` |
| 7 | `missing_check_in` | NULL or blank `check_in` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (1/1 rows)

| total_rows | missing_guest_id | missing_guest_name | missing_nationality | missing_booking_status | missing_nightly_rate | missing_check_in |
|---|---|---|---|---|---|---|
| 20 | 1 | 3 | 1 | 1 | 2 | 2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
