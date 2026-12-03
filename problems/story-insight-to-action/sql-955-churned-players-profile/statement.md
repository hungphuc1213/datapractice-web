# Who Churned from the Mini-game?

> Course: **Data Storytelling** · Topic: **From Insight to Recommendation** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Pixel Farm, a fictional mini-game inside a super-app. Many players stopped playing last month. The product lead asks: who churned, and where should we act first?

## Data

**`players`**

| Column | Type | Description |
|---|---|---|
| `player_id` | INTEGER | player |
| `channel` | TEXT | how the player found the game |
| `join_date` | DATE | first play |
| `level_reached` | INTEGER | highest level reached |
| `is_payer` | BOOLEAN | bought anything in the game |
| `last_active_date` | DATE | last day played |

**`report_settings`**

| Column | Type | Description |
|---|---|---|
| `snapshot_date` | DATE | date of the analysis |
| `churn_days` | INTEGER | days without playing that count as churn |

## Requirements

- A player has **churned** when `snapshot_date - last_active_date >= churn_days`.
- Segment players by `channel` and by level group: 'early' (level < 5) or 'engaged' (level ≥ 5).
- Per segment: `players`, `churned`, `churn_rate` (%, 2 decimals), `payer_share` = % of the segment's churned players who are payers (2 decimals; NULL if nobody churned).
- Only segments with at least 3 players.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | acquisition channel |
| 2 | `level_group` | 'early' or 'engaged' |
| 3 | `players` | players in the segment |
| 4 | `churned` | churned players |
| 5 | `churn_rate` | % churned |
| 6 | `payer_share` | % of churned players who paid |

**Sorting:** By `churn_rate` descending, then `channel`, `level_group` A→Z.

## Example output on the sample data (4/4 rows)

| channel | level_group | players | churned | churn_rate | payer_share |
|---|---|---|---|---|---|
| Push | early | 5 | 3 | 60 | 66.67 |
| Friend invite | engaged | 7 | 3 | 42.86 | 0 |
| Push | engaged | 16 | 4 | 25 | 0 |
| Home banner | engaged | 14 | 3 | 21.43 | 33.33 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
