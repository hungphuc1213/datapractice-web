## Approach

1. Compute conversion with * 1.0 so the division is not an integer division.
2. PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY conv) with GROUP BY region gives the regional median; join it back to the stores.
3. Keep only the stores below the median before summing, otherwise stores above it cancel out the opportunity.

## Reference query

```sql
WITH s AS (
    SELECT store_id, region, visitors, avg_basket, buyers * 1.0 / visitors AS conv
    FROM store_metrics
),
m AS (
    SELECT region, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY conv) AS center_conv
    FROM s
    GROUP BY region
)
SELECT s.region,
       COUNT(*) AS stores_below,
       ROUND(SUM(s.visitors * (m.center_conv - s.conv) * s.avg_basket)) AS extra_revenue
FROM s
JOIN m ON m.region = s.region
WHERE s.conv < m.center_conv
GROUP BY s.region
ORDER BY extra_revenue DESC, s.region;
```

## Common mistakes

- uses the average conversion as the benchmark instead of the median
- keeps stores above the median (negative gaps reduce the total)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
