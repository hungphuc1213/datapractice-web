# Find the Weakest Step of the Funnel

> Course: **Marketing & Growth Analytics** · Topic: **Channels & Funnel** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. The shop knows that 2% of visitors buy. It does not know where the others leave. Build the funnel from the event log.

## Data

**`events`**

| Column | Type | Description |
|---|---|---|
| `event_id` | INTEGER | event |
| `session_id` | INTEGER | visit session |
| `event_type` | TEXT | 'visit', 'product', 'cart' or 'order'; the same step can appear several times in a session |
| `event_time` | TIMESTAMP | time |

## Requirements

- Steps in the order 1 visit, 2 product, 3 cart, 4 order.
- `sessions` counts each session **once** per step.
- `step_rate_pct` = sessions of this step / sessions of the **previous** step × 100, 1 decimal. `lost` = sessions lost since the previous step. Both NULL for step 1.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `step_no` | 1 to 4 |
| 2 | `step` | name of the step |
| 3 | `sessions` | sessions reaching the step |
| 4 | `step_rate_pct` | share of the previous step |
| 5 | `lost` | sessions lost |

**Sorting:** By `step_no`.

## Example output on the sample data (4/4 rows)

| step_no | step | sessions | step_rate_pct | lost |
|---|---|---|---|---|
| 1 | visit | 75 | NULL | NULL |
| 2 | product | 54 | 72 | 21 |
| 3 | cart | 27 | 50 | 27 |
| 4 | order | 16 | 59.3 | 11 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
