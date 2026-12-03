## Approach

1. Group by the two dimensions: `GROUP BY city, service_tier`.
2. `COUNT(*)` gives all requested trips in the group.
3. Count completed trips without dropping rows: `COUNT(*) FILTER (WHERE status = 'completed')`. Filtering in WHERE would remove the other requests and even whole groups.
4. `SUM(fare)` is NULL for a group with no fare at all, so wrap it: `COALESCE(SUM(fare), 0)`, same for tips.

## Reference query

```sql
SELECT
    city,
    service_tier,
    COUNT(*)                                      AS trips_requested,
    COUNT(*) FILTER (WHERE status = 'completed')  AS trips_completed,
    COALESCE(SUM(fare), 0)                        AS total_fare,
    COALESCE(SUM(tip), 0)                         AS total_tips
FROM trips
GROUP BY city, service_tier;
```

## Common mistakes

- COUNT(*) used for trips_completed → counts every request
- Filters completed trips in WHERE → wrong trips_requested and groups without completed trips vanish
- SUM without COALESCE → NULL instead of 0 for groups with no completed trip

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
