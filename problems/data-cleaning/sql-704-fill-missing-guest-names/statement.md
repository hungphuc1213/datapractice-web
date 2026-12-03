# Fill Missing Guest Names

> Topic: **Data Cleaning in SQL** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. Some bookings have no guest name at all, or a name made only of spaces. The check-in kiosk cannot print an empty name on the key card, so every booking needs a clean name or a placeholder.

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

- A name is **missing** when `guest_name` is NULL or blank. A text value is **blank** when it is an empty string or contains only space characters. `NULLIF(TRIM(x), '')` turns blank values into NULL, so `NULLIF(TRIM(x), '') IS NULL` is true for NULL **and** blank values.
- `guest_name` (output): `'Unknown Guest'` when the name is missing, otherwise `INITCAP(TRIM(guest_name))`. Spaces inside the name are kept as they are.
- PostgreSQL `INITCAP` upper-cases the first letter of every word and lower-cases the rest; a new word starts after any character that is not a letter or digit, so `'jae-won choi'` → `'Jae-Won Choi'`.
- `name_filled` = `1` when the placeholder was used, otherwise `0`.
- Return one row per booking.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `guest_name` | Clean name or `'Unknown Guest'` |
| 3 | `name_filled` | `1` / `0` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (20/20 rows)

| booking_id | guest_name | name_filled |
|---|---|---|
| 1 | Linh Pham | 0 |
| 2 | Jae-Won Choi | 0 |
| 3 | Aiko Tanaka | 0 |
| 4 | Linh Pham | 0 |
| 5 | Unknown Guest | 1 |
| 6 | Unknown Guest | 1 |
| 7 | Jae-Won Choi | 0 |
| 8 | Marco Bellini | 0 |
| 9 | Aiko Tanaka | 0 |
| 10 | Sofia Reyes | 0 |
| 11 | Walk-In Guest | 0 |
| 12 | Marco Bellini | 0 |
| 13 | Noor Haddad | 0 |
| 14 | Noor Haddad | 0 |
| 15 | Unknown Guest | 1 |
| 16 | Chloe Park | 0 |
| 17 | Tomas Novak | 0 |
| 18 | Hana Sato | 0 |
| 19 | Sofia Reyes | 0 |
| 20 | Omar Diallo | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
