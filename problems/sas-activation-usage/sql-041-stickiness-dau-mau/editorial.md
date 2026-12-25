## Approach

1. Two steps: users per day, then the average over the month.
2. Divide the sum by 30. `AVG` only sees the days that have rows.

## Reference query

```sql
WITH d AS (SELECT plan, activity_date, COUNT(DISTINCT user_id) AS dau FROM activity GROUP BY plan, activity_date),
m AS (SELECT plan, COUNT(DISTINCT user_id) AS mau FROM activity GROUP BY plan)
SELECT m.plan, m.mau, ROUND(SUM(d.dau) / 30.0, 2) AS avg_dau, ROUND(SUM(d.dau) / 30.0 / m.mau * 100, 1) AS stickiness_pct
FROM m JOIN d ON d.plan = m.plan GROUP BY m.plan, m.mau ORDER BY stickiness_pct DESC, m.plan;
```

## Common mistakes

- counts rows instead of users: one busy user looks like three
- averages only the days with activity: weekends disappear

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
