## Approach

1. Keep only Lumora trips: `WHERE city = 'Lumora'`.
2. The answer is a single row, so use aggregates without `GROUP BY`.
3. `COUNT(*)` counts all requests; `COUNT(fare)` counts only trips that have a fare (completed trips), because COUNT(column) skips NULL.
4. `SUM`, `AVG`, `MIN`, `MAX` also ignore NULL. Round averages with `ROUND(AVG(x)::numeric, 2)`.

## Reference query

```sql
SELECT
    COUNT(*)                          AS total_trips,
    COUNT(fare)                       AS completed_trips,
    COUNT(rating)                     AS rated_trips,
    SUM(fare)                         AS total_fare,
    ROUND(AVG(fare)::numeric, 2)      AS avg_fare,
    ROUND(AVG(rating)::numeric, 2)    AS avg_rating,
    MAX(distance_km)                  AS max_distance_km,
    MIN(requested_at)                 AS first_request_at,
    MAX(requested_at)                 AS last_request_at
FROM trips
WHERE city = 'Lumora';
```

## Common mistakes

- COALESCE(fare, 0) inside AVG → non-completed requests drag the average down
- COUNT(*) used for completed_trips → counts cancelled / no-show requests too
- Forgets WHERE city = 'Lumora' → summarises every city

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
