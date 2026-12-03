# Standardize Booking Status

> Topic: **Data Cleaning in SQL** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. The `booking_status` column was typed by hand: `'Confirmed'`, `'CONFIRMED '`, `'confirm'`, `'cancelled'`, `'no show'`... The Revenue team wants a clean status label and the number of bookings per label.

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

- Build a clean status for every booking with the rules below, checked **from top to bottom** (`key` = `LOWER(TRIM(booking_status))`):

| Condition (`key = LOWER(TRIM(booking_status))`) | Clean status |
|---|---|
| `booking_status` is NULL or blank | `'Unknown'` |
| `key` is `'confirmed'` or `'confirm'` | `'Confirmed'` |
| `key` is `'cancelled'` or `'canceled'` | `'Cancelled'` |
| `key` is `'no-show'` or `'no show'` | `'No-Show'` |
| `key` is `'checked out'` or `'checked-out'` | `'Checked Out'` |
| any other value | `INITCAP(TRIM(booking_status))`, e.g. `' on HOLD'` → `'On Hold'`, `'noshow'` → `'Noshow'` |

- The key must be **exactly** one of the listed values: `'no  show'` (two spaces) or `'noshow'` are not in the list, so they go to the last rule.
- A text value is **blank** when it is an empty string or contains only space characters. `NULLIF(TRIM(x), '')` turns blank values into NULL, so `NULLIF(TRIM(x), '') IS NULL` is true for NULL **and** blank values.
- Count the bookings per clean status. Every row of `bookings` is counted exactly once (including the `'Unknown'` ones).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `status_clean` | Clean status label |
| 2 | `booking_count` | Number of bookings with that label |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (6/6 rows)

| status_clean | booking_count |
|---|---|
| Unknown | 1 |
| Checked Out | 1 |
| Confirmed | 10 |
| On Hold | 2 |
| Cancelled | 3 |
| No-Show | 3 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
