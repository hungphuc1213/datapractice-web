# Budget from Text to Number

> Course: **SQL Fundamentals** · Topic: **Strings, NULLs & Casting** · Difficulty: **medium** · Dialect: **PostgreSQL**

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

- Convert `budget` to a number: remove spaces at both ends and the thousands separators `,`, then CAST to NUMERIC. A blank text (only spaces) means **unknown** (NULL), **not** 0.
- Per `source` (NULL source → `'Unknown'`): `leads` = all leads, `with_budget` = leads with a known budget, `avg_budget` = average of the known budgets, rounded to 0 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `source` | source or 'Unknown' |
| 2 | `leads` | all leads |
| 3 | `with_budget` | leads with a known budget |
| 4 | `avg_budget` | average known budget, 0 decimals |

**Sorting:** By `source` ascending.

## Example output on the sample data (7/7 rows)

| source | leads | with_budget | avg_budget |
|---|---|---|---|
| Facebook Ads | 1 | 0 | NULL |
| Google Ads | 3 | 2 | 1100000 |
| Referral | 5 | 3 | 3266667 |
| TikTok Ads | 3 | 3 | 3066667 |
| Unknown | 3 | 3 | 2300000 |
| Website | 2 | 2 | 400000 |
| facebook ads | 2 | 2 | 2300000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
