# First Booking per Guest

> Topic: **Data Cleaning in SQL** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. The Loyalty team wants to know through which booking each guest account first arrived. Because records from partner agencies arrive late and IDs come from different sources, "first" must be decided by `created_at`, not by `booking_id`.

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

- Ignore rows whose `guest_id` is NULL.
- For each `guest_id`, keep **exactly one** row: the one with the earliest `created_at`.
- Tie-breaker: if several rows of the same guest share the earliest `created_at`, keep the one with the **smallest `booking_id`**.
- Tip: `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` with a complete `ORDER BY` gives a deterministic result.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `guest_id` | Guest ID |
| 2 | `booking_id` | Booking ID of the kept row |
| 3 | `hotel_id` | Hotel of the kept row |
| 4 | `created_at` | `created_at` of the kept row |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (11/11 rows)

| guest_id | booking_id | hotel_id | created_at |
|---|---|---|---|
| 501 | 1 | 1 | 2025-02-10 09:15:00 |
| 502 | 2 | 2 | 2025-02-11 10:02:00 |
| 503 | 3 | 3 | 2025-02-12 18:30:00 |
| 504 | 5 | 2 | 2025-02-14 21:10:00 |
| 505 | 6 | 3 | 2025-02-15 11:00:00 |
| 506 | 12 | 1 | 2025-02-05 08:00:00 |
| 507 | 10 | 5 | 2025-02-17 09:00:00 |
| 508 | 13 | 2 | 2025-02-18 19:00:00 |
| 509 | 16 | 3 | 2024-01-20 20:00:00 |
| 510 | 17 | 4 | 2025-02-19 17:20:00 |
| 511 | 20 | 5 | 2025-02-21 21:45:00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
