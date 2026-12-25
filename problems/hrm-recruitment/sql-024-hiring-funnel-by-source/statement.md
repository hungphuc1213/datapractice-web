# Hiring Funnel and Cost per Hire

> Course: **HR & People Analytics** · Topic: **Recruitment Analytics** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. Recruitment pays for four sources. Compare them from the first application to the accepted offer.

## Data

**`applications`**

| Column | Type | Description |
|---|---|---|
| `application_id` | INTEGER | application |
| `source` | TEXT | source |
| `interviewed` | TEXT | 'yes' or 'no' |
| `offer` | TEXT | 'none', 'accepted' or 'declined' |

**`source_costs`**

| Column | Type | Description |
|---|---|---|
| `source` | TEXT | source |
| `cost` | INTEGER | total cost of the source (VND) |

## Requirements

- One row for **every** source in `source_costs`, also without applications.
- `offers` = accepted + declined. `hires` = accepted.
- `offer_acceptance_pct` = hires / offers × 100, 1 decimal. `cost_per_hire` = cost / hires, 0 decimals. NULL when the divisor is 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `source` | source |
| 2 | `applicants` | applications |
| 3 | `interviewed` | interviewed |
| 4 | `offers` | offers made |
| 5 | `hires` | offers accepted |
| 6 | `offer_acceptance_pct` | acceptance rate |
| 7 | `cost_per_hire` | cost per hire |

**Sorting:** By `source` A→Z.

## Example output on the sample data (4/4 rows)

| source | applicants | interviewed | offers | hires | offer_acceptance_pct | cost_per_hire |
|---|---|---|---|---|---|---|
| Agency | 13 | 10 | 4 | 2 | 50 | 67500000 |
| Job site | 59 | 17 | 5 | 3 | 60 | 24000000 |
| Referral | 13 | 12 | 8 | 6 | 75 | 4166667 |
| University fair | 0 | 0 | 0 | 0 | NULL | NULL |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
