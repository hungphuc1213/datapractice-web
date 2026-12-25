# Deduplicate without Losing Customers

> Course: **AI for Data Analyst** · Topic: **Data Cleaning & Text Classification** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

Kite Commerce merges customer lists from two systems. The assistant proposed a deduplication query. The CRM manager noticed that the same person still appears several times, while customers without an e-mail shrank to a single row.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Write SQL that removes duplicate customers by e-mail and keeps the latest record.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`customers_raw`**

| Column | Type | Description |
|---|---|---|
| `record_id` | INTEGER | source record |
| `email` | TEXT | e-mail as typed, may be NULL |
| `city` | TEXT | city |
| `updated_at` | DATE | last update |

## Requirements

- `email_key` = e-mail in lower case without outer spaces.
- Per `email_key` keep the record with the latest `updated_at`. On a tie keep the highest `record_id`.
- Records without an e-mail cannot be compared: keep **all** of them, with `email_key` NULL.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `record_id` | kept record |
| 2 | `email_key` | normalised e-mail |
| 3 | `city` | city |
| 4 | `updated_at` | last update |

**Sorting:** By `record_id` ascending.

## Example output on the sample data (12/12 rows)

| record_id | email_key | city | updated_at |
|---|---|---|---|
| 1 | an@example.com | Hue | 2026-06-14 |
| 4 | binh@example.com | Da Nang | 2026-02-22 |
| 6 | chi@example.com | Can Tho | 2026-06-11 |
| 8 | dung@example.com | Can Tho | 2026-01-31 |
| 10 | giang@example.com | Can Tho | 2026-05-06 |
| 12 | hoa@example.com | Can Tho | 2026-06-12 |
| 15 | khanh@example.com | Da Nang | 2026-07-18 |
| 17 | linh@example.com | Ha Noi | 2026-05-22 |
| 18 | minh@example.com | Ha Noi | 2026-03-10 |
| 19 | NULL | Hue | 2026-03-02 |
| 20 | NULL | Ha Noi | 2026-04-11 |
| 22 | tie@example.com | Da Nang | 2026-05-05 |

## Need a hint?

> [!HINT] Hint 1
>
> There are two mistakes. The draft shows a cleaned e-mail, but which column does `PARTITION BY` use? And in which group do all the customers without an e-mail end up?

> [!HINT] Hint 2 (close to the answer)
>
> Clean the e-mail in a first CTE, then `PARTITION BY` the cleaned column. In the last `WHERE`, also keep the rows whose `email_key` is NULL.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
