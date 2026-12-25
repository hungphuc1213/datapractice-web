# Which Prompt Version Wins?

> Course: **AI for Data Analyst** · Topic: **Prompt Engineering for Analysis** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

Kite Commerce tests three versions of a text-to-SQL prompt on the same business questions. A question can be run several times with the same version. The team agreed to score only the **last run** of each question, so that no version benefits from extra tries.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Compare the accuracy of the three prompt versions in prompt_runs.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`prompt_runs`**

| Column | Type | Description |
|---|---|---|
| `run_id` | INTEGER | one execution |
| `case_id` | INTEGER | business question |
| `prompt_version` | TEXT | prompt version |
| `run_no` | INTEGER | 1, 2, 3… within the question and version |
| `is_correct` | BOOLEAN | result equals the verified answer |
| `total_tokens` | INTEGER | tokens used |

## Requirements

- For each question and version keep only the run with the highest `run_no`.
- Per `prompt_version`: `cases`, `correct`, `accuracy` = correct / cases × 100 (2 decimals).
- `avg_tokens` = average tokens of the kept runs (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `prompt_version` | prompt version |
| 2 | `cases` | questions scored |
| 3 | `correct` | correct questions |
| 4 | `accuracy` | % correct |
| 5 | `avg_tokens` | average tokens |

**Sorting:** By `accuracy` descending, then `prompt_version` A→Z.

## Example output on the sample data (3/3 rows)

| prompt_version | cases | correct | accuracy | avg_tokens |
|---|---|---|---|---|
| v3-examples | 9 | 9 | 100 | 1292.67 |
| v2-context | 9 | 5 | 55.56 | 1273.56 |
| v1-basic | 9 | 4 | 44.44 | 1344 |

## Need a hint?

> [!HINT] Hint 1
>
> The `cases` column is right, the others are not. If a question was run three times, how many times does the draft count it in `correct`?

> [!HINT] Hint 2 (close to the answer)
>
> In a CTE, number the runs with `ROW_NUMBER() OVER (PARTITION BY prompt_version, case_id ORDER BY run_no DESC)`. Row 1 is the last run: keep only that one before you count.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
