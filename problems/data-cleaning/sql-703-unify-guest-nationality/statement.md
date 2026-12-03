# Unify Guest Nationality Spellings

> Topic: **Data Cleaning in SQL** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. The same nationality is written in many ways (`'Viet Nam'`, `'VN'`, `' vietnam '`, `'Korea, South'`, `'K.R.'`). The Marketing team gave you an official list of variants to unify; everything else must be left as it is so that they can review it later.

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

- Compute a normalized key for every booking: `key = LOWER(REPLACE(TRIM(nationality), '.', ''))` (remove leading/trailing spaces, remove **every** dot, convert to lower case). Example: `' V.N. '` → `'vn'`.
- Map the key with this table (the key must be **exactly** one of the listed values):

| `key` value | Clean nationality |
|---|---|
| `'vietnam'`, `'viet nam'`, `'vn'` | `'Vietnam'` |
| `'south korea'`, `'korea, south'`, `'republic of korea'`, `'kr'` | `'South Korea'` |
| `'japan'`, `'jp'` | `'Japan'` |

- Any other value is left **untouched**: `nationality_clean` = the original `nationality`, exactly as stored. This includes other nationalities (`'Thailand'`), spellings that are not in the list (`'Viet-Nam'`, `'Korea South'`, `'viet  nam'` with two spaces), blank values and NULL (NULL stays NULL).
- Return one row per booking.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `nationality` | Original `nationality` value |
| 3 | `nationality_clean` | Unified nationality |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (20/20 rows)

| booking_id | nationality | nationality_clean |
|---|---|---|
| 1 | Vietnam | Vietnam |
| 2 | Korea, South | South Korea |
| 3 | Japan | Japan |
| 4 | Viet Nam | Vietnam |
| 5 | `' vietnam '` | Vietnam |
| 6 | KR | South Korea |
| 7 | South Korea | South Korea |
| 8 | VN | Vietnam |
| 9 | Thailand | Thailand |
| 10 | japan | Japan |
| 11 | Vietnam | Vietnam |
| 12 | Vietnam | Vietnam |
| 13 | Italia | Italia |
| 14 | Italia | Italia |
| 15 | `' vietnam '` | Vietnam |
| 16 | K.R. | South Korea |
| 17 | `'   '` | `'   '` |
| 18 | jp | Japan |
| 19 | Japan | Japan |
| 20 | Republic of Korea | South Korea |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- In the example table, text values with leading or trailing spaces are shown in quotes, e.g. `' vietnam '`.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
