## Approach

1. Every rider must appear, so start from `riders` and `LEFT JOIN rides`.
2. Put the status filter in the ON clause; in WHERE it would remove riders without completed rides.
3. Group by the rider columns. `COUNT(rd.ride_id)` counts only real matches (0 for riders without rides), unlike `COUNT(*)` which would give 1.
4. `SUM` of no rows is NULL, so wrap it: `COALESCE(SUM(rd.fare), 0)`.

## Reference query

```sql
SELECT
    p.rider_id,
    p.rider_name,
    p.home_district,
    COALESCE(SUM(rd.fare), 0) AS total_fare,
    COUNT(rd.ride_id)            AS completed_ride_count
FROM riders p
LEFT JOIN rides rd
    ON p.rider_id = rd.rider_id
   AND rd.ride_status = 'completed'
GROUP BY p.rider_id, p.rider_name, p.home_district;
```

## Common mistakes

- COUNT(*) instead of COUNT(rd.ride_id) → riders without rides are counted as 1
- INNER JOIN → riders without rides disappear
- No COALESCE → total_fare is NULL instead of 0

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
