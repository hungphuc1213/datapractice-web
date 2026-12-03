## Approach

1. CROSS JOIN the one-row settings table so the snapshot and threshold are available on every row.
2. Subtracting two DATEs gives a number of days in PostgreSQL.
3. Build the flags once, then aggregate with FILTER; HAVING drops tiny segments.

## Reference query

```sql
WITH f AS (
    SELECT p.channel,
           CASE WHEN p.level_reached < 5 THEN 'early' ELSE 'engaged' END AS level_group,
           p.is_payer,
           (s.snapshot_date - p.last_active_date) >= s.churn_days AS churned
    FROM players p
    CROSS JOIN report_settings s
)
SELECT channel, level_group, COUNT(*) AS players, COUNT(*) FILTER (WHERE churned) AS churned,
       ROUND(COUNT(*) FILTER (WHERE churned) * 100.0 / COUNT(*), 2) AS churn_rate,
       ROUND(COUNT(*) FILTER (WHERE churned AND is_payer) * 100.0 / NULLIF(COUNT(*) FILTER (WHERE churned), 0), 2) AS payer_share
FROM f
GROUP BY channel, level_group
HAVING COUNT(*) >= 3
ORDER BY churn_rate DESC, channel, level_group;
```

## Common mistakes

- uses `>` instead of `>=` for the churn threshold
- payer_share divides by all players of the segment

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
