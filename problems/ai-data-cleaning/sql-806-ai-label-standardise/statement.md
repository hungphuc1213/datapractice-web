# Tame the AI Labels

> Course: **AI for Data Analyst** · Topic: **Data Cleaning & Text Classification** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

An AI model labels the support tickets of Kite Commerce. It was not given a fixed list, so the same topic comes back in many spellings. The team keeps a table of approved labels. Anything else must go to a person.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Count the tickets per approved label by joining tickets with label_map.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`tickets`**

| Column | Type | Description |
|---|---|---|
| `ticket_id` | INTEGER | support ticket |
| `ai_label` | TEXT | label written by the model, may be NULL |

**`label_map`**

| Column | Type | Description |
|---|---|---|
| `raw_label` | TEXT | accepted spelling, lower case, no outer spaces |
| `clean_label` | TEXT | approved label |

## Requirements

- Compare labels ignoring case and outer spaces.
- `label` = `clean_label` from the map, or `'Needs review'` when the label is missing or not in the map.
- Per `label`: `tickets` and `share` = % of **all** tickets (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `label` | approved label or 'Needs review' |
| 2 | `tickets` | number of tickets |
| 3 | `share` | % of all tickets |

**Sorting:** By `tickets` descending, then `label` A→Z.

## Example output on the sample data (4/4 rows)

| label | tickets | share |
|---|---|---|
| Delivery | 15 | 46.88 |
| Refund | 7 | 21.88 |
| Needs review | 5 | 15.63 |
| Product quality | 5 | 15.63 |

## Need a hint?

> [!HINT] Hint 1
>
> Add up the `tickets` column of the draft and compare it with the number of rows in the `tickets` table. Which tickets have disappeared?

> [!HINT] Hint 2 (close to the answer)
>
> Keep every ticket with a `LEFT JOIN`, then use `COALESCE` to turn a missing `clean_label` into `'Needs review'`, in `SELECT` and in `GROUP BY`.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
