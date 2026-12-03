# Clean Nightly Rates per Hotel

> Topic: **Data Cleaning in SQL** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. Finance wants the total booked nightly rate of every hotel, but `nightly_rate` contains errors: negative values caused by a refund bug and NULLs from a broken partner feed.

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

**`hotels`**

| Column | Type | Description |
|---|---|---|
| `hotel_id` | INTEGER | Hotel ID (primary key) |
| `hotel_name` | TEXT | Hotel name |
| `city` | TEXT | City |

## Requirements

- A rate is **invalid** when `nightly_rate` is NULL or negative (`< 0`). `0` is a **valid** rate (free night with a voucher).
- Clean rate = `0` for an invalid rate, otherwise `nightly_rate`.
- For **every** hotel in `hotels`, including hotels that have no booking at all:
  - `booking_count` = number of bookings of the hotel (all statuses),
  - `invalid_rate_count` = number of those bookings with an invalid rate,
  - `clean_rate_total` = sum of the clean rates.
  - A hotel without bookings shows `0` in all three columns (not NULL).
- Bookings whose `hotel_id` is NULL or does not exist in `hotels` are ignored.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `hotel_id` | Hotel ID |
| 2 | `hotel_name` | Hotel name |
| 3 | `booking_count` | Number of bookings |
| 4 | `invalid_rate_count` | Number of bookings with an invalid rate |
| 5 | `clean_rate_total` | Sum of clean nightly rates (USD) |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (6/6 rows)

| hotel_id | hotel_name | booking_count | invalid_rate_count | clean_rate_total |
|---|---|---|---|---|
| 4 | Lantern Bay Resort | 2 | 1 | 130 |
| 5 | Skyline Nest | 4 | 1 | 440 |
| 6 | Willow Garden Hostel | 0 | 0 | 0 |
| 3 | Cedar Loft Hotel | 4 | 0 | 290 |
| 2 | Maple Court Suites | 6 | 2 | 470 |
| 1 | Harborlight Inn | 4 | 0 | 285 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
