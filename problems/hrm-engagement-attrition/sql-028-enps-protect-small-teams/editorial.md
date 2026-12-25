## Approach

1. Start from `teams` with a `LEFT JOIN`.
2. `CASE` without `ELSE` returns NULL.
3. Passives stay in the denominator.

## Reference query

```sql
SELECT t.team, t.employees, COUNT(a.answer_id) AS answers, ROUND(COUNT(a.answer_id) * 100.0 / t.employees, 1) AS response_rate_pct,
       CASE WHEN COUNT(a.answer_id) >= 5 THEN ROUND((COUNT(*) FILTER (WHERE a.score >= 9) - COUNT(*) FILTER (WHERE a.score <= 6)) * 100.0 / COUNT(a.answer_id), 1) END AS enps
FROM teams t LEFT JOIN answers a ON a.team = t.team GROUP BY t.team, t.employees ORDER BY t.team;
```

## Common mistakes

- publishes the score of a team with fewer than 5 answers
- divides by promoters and detractors only: scores 7 and 8 are forgotten

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
