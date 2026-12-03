## Approach

1. GROUP BY channel.
2. Build every ratio from SUMs: ratio of totals, not average of ratios.
3. NULLIF(SUM(conversions), 0) turns a zero denominator into NULL.

## Reference query

```sql
SELECT
    channel,
    SUM(spend) AS spend,
    ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr,
    ROUND(SUM(spend)::numeric / NULLIF(SUM(conversions), 0), 0) AS cpa,
    ROUND(SUM(revenue)::numeric / SUM(spend), 2) AS roas
FROM ad_daily
GROUP BY channel
ORDER BY roas DESC, channel;
```

## Common mistakes

- averages the daily CTRs instead of dividing the totals
- CPA divides spend by clicks (that is CPC)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
