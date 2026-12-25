## Approach

1. State the grain first: the score needs one row per question and version.
2. ROW_NUMBER with run_no descending marks the last run.
3. Aggregate only the rows with rn = 1.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Compare the accuracy of the three prompt versions in prompt_runs.
A question can be run several times with the same version. Score only the run with the highest run_no for each case_id and prompt_version.
```

## Reference query

```sql
WITH ranked AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY prompt_version, case_id ORDER BY run_no DESC) AS rn
    FROM prompt_runs
)
SELECT prompt_version, COUNT(*) AS cases, COUNT(*) FILTER (WHERE is_correct) AS correct,
       ROUND(COUNT(*) FILTER (WHERE is_correct) * 100.0 / COUNT(*), 2) AS accuracy,
       ROUND(AVG(total_tokens), 2) AS avg_tokens
FROM ranked
WHERE rn = 1
GROUP BY prompt_version
ORDER BY accuracy DESC, prompt_version;
```

## Common mistakes

- scores every run instead of the last run of each question
- keeps the first run instead of the last

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
