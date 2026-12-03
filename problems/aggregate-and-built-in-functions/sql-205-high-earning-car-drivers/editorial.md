## Approach

1. Row filters go in `WHERE`: completed trips only, and only the car tiers (`service_tier IN ('Car', 'Car XL')`).
2. Group by `driver_id` and compute the count, total and rounded average fare.
3. Group filters go in `HAVING`: at least 3 car trips and an average fare of **at least** 12 (`>= 12`).
4. Remember the order: WHERE filters rows before grouping, HAVING filters groups after aggregation.

## Reference query

```sql
SELECT
    driver_id,
    COUNT(*)                     AS car_trips,
    SUM(fare)                    AS total_fare,
    ROUND(AVG(fare)::numeric, 2) AS avg_fare
FROM trips
WHERE status = 'completed'
  AND service_tier IN ('Car', 'Car XL')
GROUP BY driver_id
HAVING COUNT(*) >= 3
   AND AVG(fare) >= 12;
```

## Common mistakes

- No status filter → cancelled / no-show requests are counted as trips
- Forgets the car-tier filter → Bike trips are included
- AVG(fare) > 12 → drops drivers averaging exactly 12.00

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
