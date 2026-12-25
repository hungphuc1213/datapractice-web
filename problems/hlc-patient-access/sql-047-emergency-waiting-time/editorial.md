## Approach

1. Subtracting two timestamps gives an interval. `EXTRACT(EPOCH FROM …) / 60` turns it into minutes.
2. Percentiles ignore NULL, `COUNT(*)` does not.

## Reference query

```sql
WITH w AS (SELECT v.level, t.target_min, EXTRACT(EPOCH FROM v.seen_at - v.arrived_at) / 60 AS wait_min FROM visits v JOIN targets t ON t.level = v.level)
SELECT level, COUNT(*) AS arrivals, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY wait_min)::numeric, 1) AS median_wait,
       ROUND(PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY wait_min)::numeric, 1) AS p90_wait, ROUND(COUNT(*) FILTER (WHERE wait_min <= target_min) * 100.0 / COUNT(*), 1) AS within_target_pct,
       COUNT(*) FILTER (WHERE wait_min IS NULL) AS left_without_being_seen
FROM w GROUP BY level ORDER BY level;
```

## Common mistakes

- reports the average as the typical wait
- leaves out patients who gave up: the worst cases improve the figure

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
