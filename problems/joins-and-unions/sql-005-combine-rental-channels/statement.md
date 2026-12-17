# Combine App and Kiosk Rentals

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

PedalGo also rents bikes by the day. Day rentals come from two sources with the same structure: rentals booked in the app (`app_rentals`) and rentals paid at a station kiosk (`kiosk_rentals`). The tables have no rental ID; two different rentals can share exactly the same station, date and fare.

## Data

**`app_rentals`**

| Column | Type | Description |
|---|---|---|
| `station_id` | INTEGER | Station ID |
| `rent_date` | DATE | Rental date |
| `fare` | INTEGER | Rental fare in US cents |

**`kiosk_rentals`**

| Column | Type | Description |
|---|---|---|
| `station_id` | INTEGER | Station ID |
| `rent_date` | DATE | Rental date |
| `fare` | INTEGER | Rental fare in US cents |

## Requirements

- Combine both tables into a single list of rentals and add a `channel` column that tells the source: `'app'` or `'kiosk'`.
- **Keep every rental**, including identical rows (each row is a real rental).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `station_id` | Station ID |
| 2 | `rent_date` | Rental date |
| 3 | `fare` | Rental fare |
| 4 | `channel` | `'app'` or `'kiosk'` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/11 rows)

| station_id | rent_date | fare | channel |
|---|---|---|---|
| 1 | 2026-01-03 | 85 | app |
| 1 | 2026-01-03 | 85 | kiosk |
| 1 | 2026-01-03 | 120 | app |
| 1 | 2026-02-02 | 99 | app |
| 2 | 2026-01-05 | 45 | kiosk |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
