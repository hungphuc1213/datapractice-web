# Safe Division with NULLIF

> Course: **SQL Fundamentals** · Topic: **Strings, NULLs & Casting** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at LeadHub, a fictional training center. Each ad campaign's results are in `campaigns`. Sign-up forms from ads and the website land in `leads` exactly as people typed them: extra spaces, mixed case, missing values.

## Data

**`campaigns`**

| Column | Type | Description |
|---|---|---|
| `campaign` | TEXT | campaign name |
| `clicks` | INTEGER | ad clicks (can be 0) |
| `signups` | INTEGER | leads created (can be 0) |
| `spend` | INTEGER | ad spend (VND) |

## Requirements

- `signup_rate` = signups / clicks × 100, rounded to 2 decimals; **NULL** when clicks = 0 (never 0, never an error).
- `cost_per_signup` = spend / signups, rounded to 0 decimals; **NULL** when signups = 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `campaign` | campaign name |
| 2 | `signup_rate` | signups per 100 clicks, 2 decimals |
| 3 | `cost_per_signup` | spend per signup, 0 decimals |

**Sorting:** By `campaign` ascending.

## Example output on the sample data (10/10 rows)

| campaign | signup_rate | cost_per_signup |
|---|---|---|
| CMP-001 | NULL | NULL |
| CMP-002 | 0 | NULL |
| CMP-003 | 0 | NULL |
| CMP-004 | 0 | NULL |
| CMP-005 | 12.71 | 24528 |
| CMP-006 | 4.2 | 481579 |
| CMP-007 | NULL | NULL |
| CMP-008 | 16.24 | 246875 |
| CMP-009 | NULL | NULL |
| CMP-010 | 9.46 | 11842 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
