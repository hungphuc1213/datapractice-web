# Reconcile the AI Report

> Course: **AI for Data Analyst** · Topic: **Validation & Evaluation** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

An assistant wrote the monthly revenue table of Kite Commerce. Before it goes to the board, you reconcile it with the order system. A channel can be missing from the report, or appear in the report without existing in the source.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Check the revenue in ai_report against the orders table, per channel.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `channel` | TEXT | sales channel |
| `amount` | BIGINT | order value (VND) |
| `status` | TEXT | 'completed' or 'cancelled' |

**`ai_report`**

| Column | Type | Description |
|---|---|---|
| `channel` | TEXT | channel in the report |
| `reported_revenue` | BIGINT | revenue in the report (VND) |

## Requirements

- Source revenue = sum of `amount` of **completed** orders per channel.
- One row per channel found in the source **or** the report. Show NULL where a side has no value.
- `status` = 'missing in report' (no reported value), 'not in source' (no source value), 'match' when |reported − source| ≤ 1% of source, otherwise 'mismatch'.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | channel |
| 2 | `source_revenue` | revenue in the order system |
| 3 | `reported_revenue` | revenue in the report |
| 4 | `status` | result of the check |

**Sorting:** By `channel` A→Z.

## Example output on the sample data (5/5 rows)

| channel | source_revenue | reported_revenue | status |
|---|---|---|---|
| App | 6340000 | 8025999 | mismatch |
| Kiosk | 8180000 | NULL | missing in report |
| Marketplace | 6280000 | 6311399 | match |
| Partner | NULL | 2500000 | not in source |
| Website | 4370000 | 4391849 | match |

## Need a hint?

> [!HINT] Hint 1
>
> The draft starts `FROM ai_report`. How could a channel that the report forgot ever show up?

> [!HINT] Hint 2 (close to the answer)
>
> Use a `FULL JOIN`, take the channel name from whichever side has it with `COALESCE`, and add a `CASE` branch for `'missing in report'`.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
