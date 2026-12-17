# Best Contact with COALESCE

> Course: **SQL Fundamentals** · Topic: **Strings, NULLs & Casting** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at LeadHub, a fictional training center. Sign-up forms from ads and the website land in `leads` exactly as people typed them: extra spaces, mixed case, missing values. The sales team calls or emails each lead using the best contact available.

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

- `contact`: the email (spaces at both ends removed) if there is one; otherwise the phone as stored; otherwise the text `'no contact'`. A blank email (only spaces) counts as **no email**: `NULLIF(TRIM(email), '')` turns it into NULL.
- `source`: the lead source, or `'Unknown'` when it is NULL.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | lead id |
| 2 | `contact` | email, else phone, else 'no contact' |
| 3 | `source` | source or 'Unknown' |

**Sorting:** By `lead_id` ascending.

## Example output on the sample data (15/15 rows)

| lead_id | contact | source |
|---|---|---|
| 1 | 0908886271  | Unknown |
| 2 | 0909 373 190  | TikTok Ads |
| 3 | no contact | Website |
| 4 | an38@outlook.com | Referral |
| 5 | nam34@yahoo.com | TikTok Ads |
| 6 | 0974 665 164  | Unknown |
| 7 | 0921879436 | Referral |
| 8 | 0980898122  | Google Ads |
| 9 | khanh40@gmail.com | Referral |
| 10 | minh94@outlook.com | Website |
| 11 | an10@lydemo.edu.vn | Google Ads |
| 12 | quan56@GMAIL.COM | Unknown |
| 13 | giang2@yahoo.com | TikTok Ads |
| 14 | quan91@GMAIL.COM | Referral |
| 15 | 09964676 | facebook ads |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
