## Approach

1. `LEFT JOIN` keeps rejected applications for the approval rate.
2. Two rates, two denominators: all applications, then mature loans.
3. Use `FILTER` for the condition and `NULLIF` for empty bands.

## Reference query

```sql
SELECT CASE WHEN a.score >= 700 THEN 'A 700+' WHEN a.score >= 650 THEN 'B 650-699' WHEN a.score >= 600 THEN 'C 600-649' WHEN a.score >= 550 THEN 'D 550-599' ELSE 'E below 550' END AS score_band,
       COUNT(*) AS applications, ROUND(COUNT(*) FILTER (WHERE a.decision = 'approved') * 100.0 / COUNT(*), 2) AS approval_rate_pct,
       COUNT(p.app_id) FILTER (WHERE p.months_on_book >= 12) AS mature_loans, ROUND(COUNT(*) FILTER (WHERE p.max_dpd >= 90 AND p.months_on_book >= 12) * 100.0 / NULLIF(COUNT(p.app_id) FILTER (WHERE p.months_on_book >= 12), 0), 2) AS bad_rate_pct
FROM applications a LEFT JOIN loan_performance p ON p.app_id = a.app_id GROUP BY 1 ORDER BY 1;
```

## Common mistakes

- judges loans younger than 12 months
- divides bad loans by all applications, rejected ones included
- puts the scores 550, 600, 650 and 700 in the lower band

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
