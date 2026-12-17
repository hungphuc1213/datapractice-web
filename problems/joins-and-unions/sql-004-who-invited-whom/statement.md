# Referral Pairs: Who Invited Whom

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. PedalGo runs an invite-a-friend program: the `invited_by` column stores the `rider_id` of the rider who sent the invite.

## Data

**`riders`**

| Column | Type | Description |
|---|---|---|
| `rider_id` | INTEGER | Rider ID (primary key) |
| `rider_name` | TEXT | Rider name |
| `home_district` | TEXT | Home district |
| `joined_on` | DATE | Date the rider joined PedalGo |
| `invited_by` | INTEGER | `rider_id` of the rider who invited this rider (FK → `riders.rider_id`), may be NULL or point to a rider that does not exist |

## Requirements

- For **every** rider, show their name and the name of the rider who invited them.
- If there is no inviter (`invited_by` is NULL) or `invited_by` points to a rider that does not exist → `inviter_name` is NULL.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `rider_id` | Rider ID |
| 2 | `rider_name` | Rider's name |
| 3 | `inviter_name` | Inviter's name, NULL if none |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/10 rows)

| rider_id | rider_name | inviter_name |
|---|---|---|
| 1 | Alice Carter | NULL |
| 2 | Ben Thompson | Alice Carter |
| 3 | Chloe Lee | Alice Carter |
| 4 | Daniel Price | Ben Thompson |
| 5 | Grace Hall | NULL |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
