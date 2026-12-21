## Approach

1. Keep completed trips only.
2. Assign each trip to a band with `CASE`. Test NULL first ('Unknown'), then the bounds in increasing order: `< 3` Short, `<= 8` Medium, `<= 15` Long, otherwise Very Long.
3. Group by the band (`GROUP BY 1` refers to the first selected column) and compute the count and rounded averages.
4. Check the boundaries: exactly 8 km is Medium, exactly 15 km is Long.

## Reference query

```sql
SELECT
    CASE
        WHEN distance_km IS NULL THEN 'Unknown'
        WHEN distance_km < 3 THEN 'Short'
        WHEN distance_km <= 8 THEN 'Medium'
        WHEN distance_km <= 15 THEN 'Long'
        ELSE 'Very Long'
    END                                  AS distance_band,
    COUNT(*)                             AS trip_count,
    ROUND(AVG(fare)::numeric, 2)         AS avg_fare,
    ROUND(AVG(duration_min)::numeric, 1) AS avg_duration_min
FROM trips
WHERE status = 'completed'
GROUP BY 1;
```

## Common mistakes

- distance_km < 8 for Medium → exactly 8 km lands in Long
- Forgets status = 'completed' → cancelled / no-show requests inflate the Unknown band
- No NULL branch → GPS-lost trips land in ELSE 'Very Long'

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
