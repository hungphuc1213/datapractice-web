# Normalize Phone Numbers

> Course: **SQL Fundamentals** · Topic: **Strings, NULLs & Casting** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at LeadHub, a fictional training center. Sign-up forms from ads and the website land in `leads` exactly as people typed them: extra spaces, mixed case, missing values. Before importing leads into the call-center tool, phone numbers must follow one format.

## Data

**`leads`**

| Column | Type | Description |
|---|---|---|
| `lead_id` | INTEGER | lead id |
| `full_name` | TEXT | name as typed (spaces and case not cleaned) |
| `email` | TEXT | email as typed; NULL or blank when not given |
| `phone` | TEXT | phone as typed; NULL when not given |
| `source` | TEXT | where the lead came from; NULL when unknown |
| `city` | TEXT | city as typed; NULL when not given |
| `budget` | TEXT | monthly budget typed in a text box, e.g. '1,500,000', ' 800000 ', blank or NULL |
| `created_on` | DATE | day the lead was created |

## Requirements

- Only leads with a phone (`phone` not NULL).
- `phone_clean`: keep the digits only (`REGEXP_REPLACE(phone, '[^0-9]', '', 'g')`); if the result starts with `84`, replace that `84` with `0` (`+84 912 345 678` → `0912345678`).
- `is_valid`: `'yes'` when `phone_clean` has exactly 10 digits and starts with `0`, otherwise `'no'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | lead id |
| 2 | `phone_clean` | digits only, 84 → 0 |
| 3 | `is_valid` | 'yes' / 'no' |

**Sorting:** By `lead_id` ascending.

## Example output on the sample data (15/17 rows)

| lead_id | phone_clean | is_valid |
|---|---|---|
| 1 | 0998359426 | yes |
| 2 | 0907142278 | yes |
| 3 | 0940177123 | yes |
| 4 | 0966970181 | yes |
| 5 | 0970986880 | yes |
| 6 | 0937035983 | yes |
| 8 | 0933625675 | yes |
| 9 | 0928722530 | yes |
| 11 | 0969289726 | yes |
| 12 | 0909951161 | yes |
| 13 | 0977144568 | yes |
| 14 | 0970669103 | yes |
| 15 | 0937276599 | yes |
| 16 | 0986282562 | yes |
| 17 | 09074856 | no |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
