## Approach

1. Group by campaign and sum everything first.
2. Divide the sums, not the daily rates.
3. `NULLIF(SUM(orders), 0)` protects the division.

## Reference query

```sql
SELECT campaign, SUM(spend) AS spend, ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr_pct,
       ROUND(SUM(orders) * 100.0 / SUM(clicks), 2) AS cvr_pct, ROUND(SUM(spend) * 1.0 / NULLIF(SUM(orders), 0), 0) AS cpa,
       ROUND(SUM(revenue) * 1.0 / SUM(spend), 2) AS roas
FROM ad_days GROUP BY campaign ORDER BY campaign;
```

## Common mistakes

- averages the daily rates: a tiny day counts as much as a big one
- shows a CPA of 0 for a campaign without orders, which then looks like the best one

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
