# Clean Up Driver Profiles

> Topic: **Master Aggregate & Built-in Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. Drivers fill in their profile themselves in the driver app, so the `drivers` table is messy. Before printing driver ID cards for **Lumora**, the operations team needs clean names, plates and vehicle models plus a short card label.

## Data

**`drivers`**

| Column | Type | Description |
|---|---|---|
| `driver_id` | INTEGER | Driver ID (primary key) |
| `full_name` | TEXT | Full name as typed at sign-up: mixed case, extra spaces (never blank) |
| `plate_number` | TEXT | Licence plate as typed, e.g. `' 51a-123.45 '`: may be lowercase and surrounded by spaces |
| `vehicle_model` | TEXT | Vehicle model as typed: mixed case, extra spaces; may be NULL or blank |
| `home_city` | TEXT | Home city (clean values) |
| `joined_date` | DATE | Date the driver joined ZipRide |
| `birth_year` | INTEGER | Year of birth, may be NULL |

## Requirements

- Only drivers with `home_city = 'Lumora'`.
- `full_name`: remove leading/trailing spaces, collapse any run of whitespace inside into a single space, then title case (`INITCAP`), e.g. `'  mai   linh TRAN '` → `'Mai Linh Tran'`.
- `plate`: `plate_number` without surrounding spaces, in UPPER case, with every dot `.` removed, e.g. `' 51a-123.45 '` → `'51A-12345'`.
- `vehicle_model`: cleaned exactly like `full_name`. If the model is NULL or blank (only spaces), return **NULL**.
- `name_length`: number of characters of the cleaned `full_name`.
- `card_label`: cleaned plate, then `' - '`, then the cleaned model, e.g. `'51A-12345 - Toyota Vios'`. When the cleaned model is NULL use `'Unknown'`, e.g. `'51H-24680 - Unknown'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `driver_id` | Driver ID |
| 2 | `full_name` | Clean name |
| 3 | `plate` | Clean plate |
| 4 | `vehicle_model` | Clean model or NULL |
| 5 | `name_length` | Length of the clean name |
| 6 | `card_label` | `<plate> - <model or Unknown>` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (6/6 rows)

| driver_id | full_name | plate | vehicle_model | name_length | card_label |
|---|---|---|---|---|---|
| 101 | Mai Linh Tran | 51A-12345 | Toyota Vios | 13 | 51A-12345 - Toyota Vios |
| 102 | Oscar Bell | 51B-67890 | Honda Wave | 10 | 51B-67890 - Honda Wave |
| 103 | Priya Nandakumar | 29C-00412 | NULL | 16 | 29C-00412 - Unknown |
| 107 | Ana Sofia Delgado | 30G-88888 | Ford Transit | 17 | 30G-88888 - Ford Transit |
| 108 | Kofi Mensah | 51H-24680 | NULL | 11 | 51H-24680 - Unknown |
| 109 | Ruby Ok | 29K-13579 | Vinfast Vf5 | 7 | 29K-13579 - Vinfast Vf5 |

## Notes

- `REGEXP_REPLACE(s, '\s+', ' ', 'g')` collapses repeated whitespace.
- `'a' || NULL` is NULL in PostgreSQL; `CONCAT` treats NULL as an empty string.
- `NULLIF(x, '')` turns an empty string into NULL.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
