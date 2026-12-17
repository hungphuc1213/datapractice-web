# Find Duplicate Guest Names

> Topic: **Data Cleaning in SQL** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. Guest profiles were never linked across channels, so the same person shows up with the name typed slightly differently (`'Linh Pham'`, `'LINH PHAM'`, `'  linh pham '`). Before building a repeat-guest report, the CRM team wants the list of names that appear in more than one booking.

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

- Normalize every name as `LOWER(TRIM(guest_name))`: remove leading and trailing spaces, then convert to lower case. Two names are **the same** when their normalized values are equal.
- Spaces **inside** a name are compared as they are: `'grace  kim'` (two spaces) is a different name from `'grace kim'`.
- Ignore bookings whose `guest_name` is NULL or blank. A text value is **blank** when it is an empty string or contains only space characters. `NULLIF(TRIM(x), '')` turns blank values into NULL, so `NULLIF(TRIM(x), '') IS NULL` is true for NULL **and** blank values.
- Return every normalized name that appears in **more than one** booking (more than one row). `guest_id` is not used in this problem.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `clean_name` | Normalized name `LOWER(TRIM(guest_name))` |
| 2 | `booking_count` | Number of bookings with that normalized name |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (6/6 rows)

| clean_name | booking_count |
|---|---|
| linh pham | 2 |
| noor haddad | 2 |
| jae-won choi | 2 |
| marco bellini | 2 |
| sofia reyes | 2 |
| aiko tanaka | 2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
