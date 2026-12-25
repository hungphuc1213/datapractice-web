# Route Decisions to the Right Reviewer

> Course: **AI for Data Analyst** · Topic: **AI Workflow & Capstone** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

Kite Commerce lets an AI model propose refund decisions. The policy defines three routes, and **large refunds always need a person**, however confident the model is.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Split the refund requests into auto, review and manual with routing_rules, and give the error rate.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`ai_decisions`**

| Column | Type | Description |
|---|---|---|
| `case_id` | INTEGER | refund request |
| `confidence` | NUMERIC | score of the model, 0 to 1 |
| `amount` | INTEGER | refund (VND) |
| `is_correct` | BOOLEAN | decision was right (checked later) |

**`routing_rules`**

| Column | Type | Description |
|---|---|---|
| `auto_min` | NUMERIC | lowest confidence for automatic handling (one row) |
| `review_min` | NUMERIC | lowest confidence for a review |
| `review_amount` | INTEGER | from this amount a person must review |

## Requirements

- `route` = 'manual' when `confidence` < `review_min`.
- Otherwise 'auto' when `confidence` ≥ `auto_min` **and** `amount` < `review_amount`. All remaining cases are 'review'.
- Per `route`: `cases`, `amount` (total), `error_rate` = % of cases where the decision was wrong (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `route` | 'auto', 'review' or 'manual' |
| 2 | `cases` | number of cases |
| 3 | `amount` | total refund |
| 4 | `error_rate` | % wrong decisions |

**Sorting:** By `route` A→Z.

## Example output on the sample data (3/3 rows)

| route | cases | amount | error_rate |
|---|---|---|---|
| auto | 4 | 2600000 | 25 |
| manual | 14 | 49500000 | 64.29 |
| review | 19 | 43300000 | 47.37 |

## Need a hint?

> [!HINT] Hint 1
>
> `CASE` stops at the first condition that is true. Take a request with confidence 0.97 and a very large amount: which route does the draft give it?

> [!HINT] Hint 2 (close to the answer)
>
> Test `confidence < review_min` first ('manual'). Then 'auto' needs both conditions: enough confidence and a small amount. Everything else is 'review'.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
