# Leads by Email Domain

> Course: **SQL Fundamentals** · Topic: **Strings, NULLs & Casting** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at LeadHub, a fictional training center. Sign-up forms from ads and the website land in `leads` exactly as people typed them: extra spaces, mixed case, missing values.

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

- `domain`: the part after `@` of the email, trimmed and in lowercase (`' AN5@GMAIL.COM'` → `gmail.com`).
- Leads whose email is NULL or blank (only spaces) are left out.
- `leads`: number of leads per domain.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `domain` | lowercase email domain |
| 2 | `leads` | number of leads |

**Sorting:** By `leads` descending, then `domain` ascending.

## Example output on the sample data (4/4 rows)

| domain | leads |
|---|---|
| gmail.com | 4 |
| outlook.com | 2 |
| yahoo.com | 2 |
| lydemo.edu.vn | 1 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
