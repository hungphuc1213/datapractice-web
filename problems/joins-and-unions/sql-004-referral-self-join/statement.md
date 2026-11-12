# Who Referred Whom?

> Topic: **Joins & Unions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. The wallet runs a refer-a-friend program: the `referrer_id` column stores the `user_id` of the person who referred the user.

## Data

**`users`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | User ID (primary key) |
| `full_name` | TEXT | Full name |
| `city` | TEXT | City |
| `signup_date` | DATE | Wallet sign-up date |
| `referrer_id` | INTEGER | `user_id` of the person who referred this user (FK → `users.user_id`), may be NULL or point to a user that does not exist |

## Requirements

- For **every** user, show their name and the name of the person who referred them.
- If there is no referrer (`referrer_id` is NULL) or `referrer_id` points to a user that does not exist → `referrer_name` is NULL.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `user_id` | User ID |
| 2 | `user_name` | User's name |
| 3 | `referrer_name` | Referrer's name, NULL if none |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/10 rows)

| user_id | user_name | referrer_name |
|---|---|---|
| 1 | Alice Carter | NULL |
| 2 | Ben Thompson | Alice Carter |
| 3 | Chloe Lee | Alice Carter |
| 4 | Daniel Price | Ben Thompson |
| 5 | Grace Hall | NULL |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
