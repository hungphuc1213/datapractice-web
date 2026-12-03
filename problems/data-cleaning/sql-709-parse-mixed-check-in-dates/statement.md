# Parse Mixed-Format Check-In Dates

> Topic: **Data Cleaning in SQL** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at StayNest, a (fictional) hotel-booking platform. Bookings are exported from the website, the mobile app, partner travel agencies and front-desk staff, and nobody validated the input: the same value is written in many ways, some fields are empty and a few numbers make no sense. `check_in` was stored as TEXT and every channel wrote it differently. Before any occupancy analysis, the team needs a real DATE column and a label that says whether each value could be parsed.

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

- Work on the trimmed value `TRIM(check_in)`.
- **Missing**: `check_in` is NULL or blank → `check_in_date` = NULL, `date_status` = `'missing'`. A text value is **blank** when it is an empty string or contains only space characters. `NULLIF(TRIM(x), '')` turns blank values into NULL, so `NULLIF(TRIM(x), '') IS NULL` is true for NULL **and** blank values.
- These four formats are accepted (the **whole** trimmed value must match):

| Format | Example | Meaning |
|---|---|---|
| `YYYY-MM-DD` | `2025-03-07` | year-month-day |
| `YYYY.MM.DD` | `2025.03.07` | year.month.day |
| `DD/MM/YYYY` | `07/03/2025` | **day**/month/year → 7 March 2025 |
| `D Mon YYYY` | `7 Mar 2025` | day, 3-letter English month abbreviation, year |

- In the numeric formats `YYYY` is exactly 4 digits and `MM`, `DD` exactly 2 digits (`'2025-3-7'`, `'7/3/2025'`, `'2025.3.7'` and `'07/03/25'` are invalid).
- In the `D Mon YYYY` format: the day with 1 or 2 digits, one space, the 3-letter month abbreviation (`Jan`, `Feb`, `Mar`, `Apr`, `May`, `Jun`, `Jul`, `Aug`, `Sep`, `Oct`, `Nov`, `Dec`) in **any letter case**, one space, a 4-digit year. Full month names (`'7 March 2025'`), other abbreviations (`'7 Sept 2025'`), a different order (`'Mar 15 2025'`) and extra spaces inside (`'7  Mar 2025'`) are invalid.
- The date must also be **possible**: year between `2000` and `2099`, month between `1` and `12`, and the day must exist in that month (April has 30 days; February has 29 days in leap years, otherwise 28, so `2024-02-29` is valid and `2025-02-29` is invalid; day `00` is invalid).
- **Valid** value → `check_in_date` = that DATE, `date_status` = `'valid'`.
- Any other non-missing value (e.g. `'TBD'`, `'2025-02-30'`, `'2025-13-01'`, `'1999-12-31'`) → `check_in_date` = NULL, `date_status` = `'invalid'`.
- **Important:** your query must **never fail** on bad input. In PostgreSQL 16, `TO_DATE('2025-02-30', 'YYYY-MM-DD')` and `'2025-02-30'::DATE` raise an error and the whole query fails. Validate first: check the pattern with a regular expression (`~`, `~*`), extract year / month / day, check the ranges and only then build the date (e.g. with `make_date(y, m, d)` inside a `CASE`). `pg_input_is_valid('2025-02-30', 'date')` (returns `false` instead of failing) can also help.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `check_in` | Original `check_in` text |
| 3 | `check_in_date` | DATE, or NULL |
| 4 | `date_status` | `'valid'` / `'missing'` / `'invalid'` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (20/20 rows)

| booking_id | check_in | check_in_date | date_status |
|---|---|---|---|
| 1 | 2025-03-07 | 2025-03-07 | valid |
| 2 | 07/03/2025 | 2025-03-07 | valid |
| 3 | 2025.03.08 | 2025-03-08 | valid |
| 4 | 9 Mar 2025 | 2025-03-09 | valid |
| 5 | TBD | NULL | invalid |
| 6 | 2025-02-30 | NULL | invalid |
| 7 | NULL | NULL | missing |
| 8 | 2025-03-11 | 2025-03-11 | valid |
| 9 | 11/03/2025 | 2025-03-11 | valid |
| 10 | `'2025-03-12 '` | 2025-03-12 | valid |
| 11 | `'  '` | NULL | missing |
| 12 | 2025-03-11 | 2025-03-11 | valid |
| 13 | 14 mar 2025 | 2025-03-14 | valid |
| 14 | 14 mar 2025 | 2025-03-14 | valid |
| 15 | TBD | NULL | invalid |
| 16 | 29/02/2024 | 2024-02-29 | valid |
| 17 | Mar 15 2025 | NULL | invalid |
| 18 | 2025-13-01 | NULL | invalid |
| 19 | 2025-03-12 | 2025-03-12 | valid |
| 20 | 31/04/2025 | NULL | invalid |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
- In the example table, text values with leading or trailing spaces are shown in quotes, e.g. `' vietnam '`.
- Leading and trailing spaces of text values in your result are ignored by the grader, but letter case and inner spaces are not.
