## Approach

1. The average of a 0/1 column is a rate.
2. `FILTER` separates the two groups.
3. The holdout shows what happens without the campaign.

## Reference query

```sql
WITH g AS (
    SELECT campaign, COUNT(*) FILTER (WHERE grp = 'exposed') AS reached, SUM(bought) FILTER (WHERE grp = 'exposed') AS buyers,
           AVG(bought) FILTER (WHERE grp = 'exposed') AS r1, AVG(bought) FILTER (WHERE grp = 'holdout') AS r0
    FROM campaign_customers GROUP BY campaign
)
SELECT campaign, reached, buyers, ROUND(r1 * 100, 1) AS exposed_rate_pct, ROUND(r0 * 100, 1) AS holdout_rate_pct, ROUND(reached * (r1 - r0), 1) AS incremental_buyers
FROM g ORDER BY campaign;
```

## Common mistakes

- credits the campaign with every buyer, also those who would have come anyway
- subtracts the numbers of buyers, although the groups have different sizes

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
