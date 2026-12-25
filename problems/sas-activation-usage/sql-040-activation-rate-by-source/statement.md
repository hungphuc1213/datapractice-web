# Activation Rate by Source

> Course: **SaaS & Product Analytics** · Topic: **Activation & Product Usage** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Users who create a project **and** invite a teammate in their first week tend to stay. The team calls that activation. Which source brings users who activate?

## Data

**`users`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | user |
| `signed_up_at` | TIMESTAMP | time of sign-up |
| `source` | TEXT | where the user came from |

**`events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | user |
| `event` | TEXT | 'create_project' or 'invite_teammate'; can happen several times |
| `event_at` | TIMESTAMP | time of the event |

## Requirements

- The data ends on 2026-06-30. Only use users who had a full 7 days: signed up **before** 2026-06-24.
- `activated` = both events happened within 7 days (7 × 24 hours) after sign-up.
- `activation_pct` = activated / sign-ups × 100, 1 decimal. Users without any event stay in the denominator.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `source` | source |
| 2 | `signups` | sign-ups with a full week |
| 3 | `activated` | activated users |
| 4 | `activation_pct` | activation rate |

**Sorting:** By `source` A→Z.

## Example output on the sample data (3/3 rows)

| source | signups | activated | activation_pct |
|---|---|---|---|
| Ads | 17 | 2 | 11.8 |
| Referral | 10 | 1 | 10 |
| Search | 15 | 7 | 46.7 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
