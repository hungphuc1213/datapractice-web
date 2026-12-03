# End-to-End Cleaned Bookings Table

> Topic: **Data Cleaning in SQL** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. The BI team wants one clean bookings table for its occupancy dashboard. Combine the cleaning rules below into a single query.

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

Apply these rules (blank = empty or only spaces; `NULLIF(TRIM(x), '') IS NULL` is true for NULL and blank values):

1. **Deduplicate bookings.** Drop rows whose `guest_id` or `hotel_id` is NULL. A guest sometimes submits the same booking (same `guest_id` **and** `hotel_id`) several times: keep only the row with the earliest `created_at` per (`guest_id`, `hotel_id`); if several rows share that earliest `created_at`, keep the smallest `booking_id`. Every other column below comes from the kept row.
2. **`guest_name`**: `'Unknown Guest'` when NULL or blank, otherwise `INITCAP(TRIM(guest_name))` (e.g. `'jae-won choi'` → `'Jae-Won Choi'`).
3. **`nationality`**: `'Unknown'` when NULL or blank. Otherwise map `key = LOWER(REPLACE(TRIM(nationality), '.', ''))`:

| `key` value | Clean nationality |
|---|---|
| `'vietnam'`, `'viet nam'`, `'vn'` | `'Vietnam'` |
| `'south korea'`, `'korea, south'`, `'republic of korea'`, `'kr'` | `'South Korea'` |
| `'japan'`, `'jp'` | `'Japan'` |

   Any other value → `TRIM(nationality)` (no other change).
4. **`booking_status`** (rules checked from top to bottom):

| Condition (`key = LOWER(TRIM(booking_status))`) | Clean status |
|---|---|
| `booking_status` is NULL or blank | `'Unknown'` |
| `key` is `'confirmed'` or `'confirm'` | `'Confirmed'` |
| `key` is `'cancelled'` or `'canceled'` | `'Cancelled'` |
| `key` is `'no-show'` or `'no show'` | `'No-Show'` |
| `key` is `'checked out'` or `'checked-out'` | `'Checked Out'` |
| any other value | `INITCAP(TRIM(booking_status))`, e.g. `' on HOLD'` → `'On Hold'`, `'noshow'` → `'Noshow'` |

5. **`nightly_rate`**: `0` when NULL or negative, otherwise unchanged (`0` stays `0`).
6. **`check_in`** (DATE): only **two** formats are accepted in this table, after `TRIM`: `YYYY-MM-DD` and `DD/MM/YYYY` (day first), with exactly 4 / 2 / 2 digits. The date must be possible (year 2000-2099, month 1-12, the day exists in that month, leap years included). Anything else - missing values, other formats such as `'9 Mar 2025'` or `'2025.03.08'`, impossible dates such as `'31/04/2025'` - becomes NULL. The query must never fail on bad input (`TO_DATE('2025-02-30', 'YYYY-MM-DD')` raises an error in PostgreSQL 16).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID of the kept row |
| 2 | `guest_id` | Guest ID |
| 3 | `guest_name` | Clean name |
| 4 | `nationality` | Clean nationality |
| 5 | `hotel_id` | Hotel ID |
| 6 | `booking_status` | Clean status |
| 7 | `nightly_rate` | Clean nightly rate (USD) |
| 8 | `check_in` | DATE, or NULL |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (14/14 rows)

| booking_id | guest_id | guest_name | nationality | hotel_id | booking_status | nightly_rate | check_in |
|---|---|---|---|---|---|---|---|
| 1 | 501 | Linh Pham | Vietnam | 1 | Confirmed | 85 | 2025-03-07 |
| 4 | 501 | Linh Pham | Vietnam | 4 | Cancelled | 0 | NULL |
| 2 | 502 | Jae-Won Choi | South Korea | 2 | Confirmed | 120 | 2025-03-07 |
| 7 | 502 | Jae-Won Choi | South Korea | 5 | No-Show | 140 | NULL |
| 9 | 503 | Aiko Tanaka | Thailand | 2 | Unknown | 110 | 2025-03-11 |
| 3 | 503 | Aiko Tanaka | Japan | 3 | Confirmed | 95 | NULL |
| 5 | 504 | Unknown Guest | Vietnam | 2 | Cancelled | 0 | NULL |
| 6 | 505 | Unknown Guest | South Korea | 3 | No-Show | 0 | NULL |
| 12 | 506 | Marco Bellini | Vietnam | 1 | Confirmed | 70 | 2025-03-11 |
| 10 | 507 | Sofia Reyes | Japan | 5 | On Hold | 150 | 2025-03-12 |
| 13 | 508 | Noor Haddad | Italia | 2 | Confirmed | 120 | NULL |
| 16 | 509 | Chloe Park | South Korea | 3 | Confirmed | 95 | 2024-02-29 |
| 17 | 510 | Tomas Novak | Unknown | 4 | Confirmed | 130 | NULL |
| 20 | 511 | Omar Diallo | South Korea | 5 | Checked Out | 0 | NULL |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
