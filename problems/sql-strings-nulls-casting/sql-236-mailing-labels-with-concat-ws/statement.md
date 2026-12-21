# Mailing Labels with CONCAT_WS

> Course: **SQL Fundamentals** · Topic: **Strings, NULLs & Casting** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at LeadHub, a fictional training center. Sign-up forms from ads and the website land in `leads` exactly as people typed them: extra spaces, mixed case, missing values. The events team prints one name badge per lead.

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

- `badge`: the clean name, then ` - `, then the clean city, e.g. `Nguyen An - Ha Noi`. Clean = spaces at both ends removed and every word capitalised (`INITCAP(TRIM(...))`); extra spaces **between** words are kept as they are and count in the length.
- When the city is NULL the badge is only the name (no trailing ` - `).
- `name_length`: number of characters of the clean name.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | lead id |
| 2 | `badge` | name - city |
| 3 | `name_length` | characters in the clean name |

**Sorting:** By `lead_id` ascending.

## Example output on the sample data (15/15 rows)

| lead_id | badge | name_length |
|---|---|---|
| 1 | Vo Quan - Da Nang | 7 |
| 2 | Nguyen Minh - Can Tho | 11 |
| 3 | Tran Quan - Ho Chi Minh | 9 |
| 4 | Nguyen An - Ho Chi Minh | 9 |
| 5 | Vo  Nam - Hai Phong | 7 |
| 6 | Le Dung - Can Tho | 7 |
| 7 | Pham Phuong | 11 |
| 8 | Tran An - Ha Noi | 7 |
| 9 | Pham Khanh - Hai Phong | 10 |
| 10 | Nguyen Minh - Can Tho | 11 |
| 11 | Nguyen An - Ho Chi Minh | 9 |
| 12 | Nguyen Quan - Da Nang | 11 |
| 13 | Bui Giang - Hai Phong | 9 |
| 14 | Dang Quan - Hai Phong | 9 |
| 15 | Vo Chi - Can Tho | 6 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
