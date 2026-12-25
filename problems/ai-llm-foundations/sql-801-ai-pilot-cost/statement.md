# What Does the AI Pilot Cost?

> Course: **AI for Data Analyst** · Topic: **LLM Fundamentals for Analysts** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

Kite Commerce, a fictional online retailer, let three teams try an AI model through an API for one month. The provider charges input tokens and output tokens at different prices, and failed calls are charged too. Finance wants the cost per team.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Write a SQL query for the token cost and the success rate of each team.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`ai_requests`**

| Column | Type | Description |
|---|---|---|
| `request_id` | INTEGER | one API call |
| `team` | TEXT | team that sent it |
| `input_tokens` | INTEGER | tokens sent to the model |
| `output_tokens` | INTEGER | tokens written by the model |
| `status` | TEXT | 'success' or 'failed' |

**`token_prices`**

| Column | Type | Description |
|---|---|---|
| `input_price` | BIGINT | VND per 1,000,000 input tokens (one row) |
| `output_price` | BIGINT | VND per 1,000,000 output tokens |

## Requirements

- Per `team`: `requests` = all calls, successful or not.
- `success_rate` = successful calls / all calls × 100 (2 decimals).
- `cost` = (input tokens × `input_price` + output tokens × `output_price`) / 1,000,000 over **all** calls (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `team` | team |
| 2 | `requests` | all calls |
| 3 | `success_rate` | % successful |
| 4 | `cost` | cost in VND |

**Sorting:** By `cost` descending, then `team` A→Z.

## Example output on the sample data (3/3 rows)

| team | requests | success_rate | cost |
|---|---|---|---|
| Finance | 13 | 100 | 4129.39 |
| Marketing | 7 | 85.71 | 2107.19 |
| Operations | 8 | 62.5 | 2024.75 |

## Need a hint?

> [!HINT] Hint 1
>
> Run the draft and compare it with the example output. Only the `cost` column differs, so the other columns can stay as they are.

> [!HINT] Hint 2 (close to the answer)
>
> The `token_prices` table has two price columns. How many of them does the draft use?

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
