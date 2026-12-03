# Exact Duplicate Bookings

> Topic: **Data Cleaning in SQL** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. A retry bug in the partner API re-sent some bookings a few seconds later with a new `booking_id`. The data team wants to find these exact copies before deleting them.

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

- The **business columns** are `guest_id`, `guest_name`, `nationality`, `hotel_id`, `booking_status`, `nightly_rate` and `check_in` (every column except `booking_id` and `created_at`).
- Two rows are **exact duplicates** when all business columns are identical **as stored**: no trimming and no case changes (`'Tomas Novak'` and `'TOMAS NOVAK'` are different values). A NULL is considered equal to a NULL in the same column.
- Return one row per group of exact duplicates that contains **at least 2 rows**:
  - `keep_booking_id` = the smallest `booking_id` of the group,
  - `copies` = number of rows in the group,
  - `duplicate_booking_ids` = all `booking_id`s of the group in ascending order, joined with a comma and no spaces, e.g. `'5,15'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `keep_booking_id` | Smallest `booking_id` of the group |
| 2 | `copies` | Number of rows in the group |
| 3 | `duplicate_booking_ids` | TEXT, e.g. `'5,15'` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (2/2 rows)

| keep_booking_id | copies | duplicate_booking_ids |
|---|---|---|
| 5 | 2 | 5,15 |
| 13 | 2 | 13,14 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
