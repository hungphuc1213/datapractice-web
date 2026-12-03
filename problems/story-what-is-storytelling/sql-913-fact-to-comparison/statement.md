# Turn a Fact into a Comparison

> Course: **Data Storytelling** · Topic: **What Is Data Storytelling?** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bean Corner, a fictional coffee chain. The weekly report only lists each store's revenue. A number alone is a fact; it starts to mean something when it is compared with something.

## Data

**`store_weekly`**

| Column | Type | Description |
|---|---|---|
| `week_start` | DATE | Monday of the week (two weeks) |
| `store` | TEXT | store |
| `revenue` | BIGINT | weekly revenue (VND) |

## Requirements

- Put the two weeks side by side for every store: `this_week` (later week) and `last_week` (earlier week).
- `change_pct` = (this_week − last_week) / last_week × 100, rounded to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | store |
| 2 | `this_week` | revenue of the later week |
| 3 | `last_week` | revenue of the earlier week |
| 4 | `change_pct` | % change week over week |

**Sorting:** By `change_pct` descending, then `store` A→Z.

## Example output on the sample data (6/6 rows)

| store | this_week | last_week | change_pct |
|---|---|---|---|
| Phu My Hung | 188876000 | 136000000 | 38.88 |
| Tan Binh | 50550000 | 40000000 | 26.38 |
| District 7 | 122757000 | 100000000 | 22.76 |
| Go Vap | 72477000 | 62000000 | 16.9 |
| Thu Duc | 80376000 | 74000000 | 8.62 |
| Hoan Kiem | 125835000 | 144000000 | -12.61 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
