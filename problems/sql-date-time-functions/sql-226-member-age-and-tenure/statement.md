# Member Age and Tenure

> Course: **SQL Fundamentals** · Topic: **Date & Time Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at BrewHub, a fictional coffee chain. The loyalty team segments members by age and by how long they have been members. The reference date is fixed: **2026-01-01** (do not use `CURRENT_DATE`).

## Data

**`members`**

| Column | Type | Description |
|---|---|---|
| `member_id` | INTEGER | loyalty member id |
| `full_name` | TEXT | member name |
| `birth_date` | DATE | date of birth |
| `joined_on` | DATE | date the member joined the loyalty program |

## Requirements

- `age`: age in **completed years** on 2026-01-01 (a member born on 2000-12-31 is 25; born on 2001-01-02 is 24), integer.
- `age_group`: `'Under 25'` if age < 25, `'25-34'` if 25 ≤ age ≤ 34, otherwise `'35+'`.
- `days_member`: days from `joined_on` to 2026-01-01 (`DATE - DATE`), integer.
- `member_months`: completed months of membership on 2026-01-01, integer (e.g. joined 2025-10-15 → 2 months).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `member_id` | member id |
| 2 | `age` | completed years |
| 3 | `age_group` | Under 25 / 25-34 / 35+ |
| 4 | `days_member` | days since joining |
| 5 | `member_months` | completed months of membership |

**Sorting:** By `member_id` ascending.

## Example output on the sample data (15/15 rows)

| member_id | age | age_group | days_member | member_months |
|---|---|---|---|---|
| 1 | 31 | 25-34 | 1187 | 38 |
| 2 | 45 | 35+ | 754 | 24 |
| 3 | 47 | 35+ | 1198 | 39 |
| 4 | 24 | Under 25 | 1091 | 35 |
| 5 | 19 | Under 25 | 1096 | 36 |
| 6 | 48 | 35+ | 1073 | 35 |
| 7 | 19 | Under 25 | 495 | 16 |
| 8 | 38 | 35+ | 1358 | 44 |
| 9 | 26 | 25-34 | 929 | 30 |
| 10 | 38 | 35+ | 938 | 30 |
| 11 | 28 | 25-34 | 39 | 1 |
| 12 | 28 | 25-34 | 254 | 8 |
| 13 | 20 | Under 25 | 288 | 9 |
| 14 | 19 | Under 25 | 871 | 28 |
| 15 | 36 | 35+ | 1309 | 42 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
