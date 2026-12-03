# Activation Rate by Install Channel

> Course: **KPI Metrics** · Topic: **Product & Growth Metrics** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Mochi Learn, a fictional language-learning app. Two teams report different numbers for "the same" metric; your job is to compute both definitions side by side.

## Data

**`installs`**

| Column | Type | Description |
|---|---|---|
| `user_id` | TEXT | user |
| `channel` | TEXT | install channel |
| `install_date` | DATE | install day |

**`events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | TEXT | user |
| `event_name` | TEXT | event |
| `event_date` | DATE | day |

## Requirements

- A user is **activated** when they have a `first_lesson_completed` event within 3 days of installing (day 0 to day 3 included).
- Per channel: `installs`, `activated` (distinct users), `activation_rate` = activated / installs × 100 (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | install channel |
| 2 | `installs` | users installed |
| 3 | `activated` | users activated |
| 4 | `activation_rate` | % activated |

**Sorting:** By `activation_rate` descending, then `channel` A→Z.

## Example output on the sample data (4/4 rows)

| channel | installs | activated | activation_rate |
|---|---|---|---|
| Facebook Ads | 3 | 2 | 66.67 |
| TikTok Ads | 4 | 2 | 50 |
| Referral | 8 | 3 | 37.5 |
| Organic | 6 | 2 | 33.33 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
