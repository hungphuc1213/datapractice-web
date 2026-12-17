## Approach

1. Clean first: `LOWER(TRIM(email))`.
2. `SPLIT_PART(text, '@', 2)` returns the second piece after splitting on `@`.
3. Filter out NULL and empty emails with `NULLIF(TRIM(email), '') IS NOT NULL`, then count per domain.

## Reference query

```sql
SELECT
    SPLIT_PART(LOWER(TRIM(email)), '@', 2) AS domain,
    COUNT(*)                               AS leads
FROM leads
WHERE NULLIF(TRIM(email), '') IS NOT NULL
GROUP BY 1
ORDER BY leads DESC, domain;
```

## Common mistakes

- does not lowercase: Gmail.com and gmail.com stay apart
- keeps blank emails as an empty domain
- does not trim: a trailing space stays in the domain

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
