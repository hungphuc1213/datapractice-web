# Search Leads with ILIKE

> Course: **SQL Fundamentals** · Topic: **Strings, NULLs & Casting** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at LeadHub, a fictional training center. Sign-up forms from ads and the website land in `leads` exactly as people typed them: extra spaces, mixed case, missing values. A sales rep asks for every lead whose name contains **nguyen** and who came from a **Facebook** ad.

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

- Keep leads whose `full_name` contains `nguyen` in **any** letter case (`Nguyen`, `NGUYEN`, `nguyen`).
- and whose `source` starts with `facebook` in any letter case (`Facebook Ads`, `facebook ads`).
- `clean_name`: `full_name` with the spaces at both ends removed and every word capitalised (`INITCAP(TRIM(...))`). Extra spaces **between** words are kept as they are.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | lead id |
| 2 | `clean_name` | trimmed, capitalised name |
| 3 | `source` | source as stored |

**Sorting:** By `lead_id` ascending.

## Example output on the sample data (2/2 rows)

| lead_id | clean_name | source |
|---|---|---|
| 12 | Nguyen Vy | facebook ads |
| 19 | Nguyen Chi | Facebook Ads |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
