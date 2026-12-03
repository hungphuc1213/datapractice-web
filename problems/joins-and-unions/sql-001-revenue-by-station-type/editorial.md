## Approach

1. Each ride needs the type of its station, so join `rides` to `stations` on `station_id`.
2. Use an `INNER JOIN`: rides whose station does not exist in `stations` have no type and must be ignored.
3. Keep completed rides only: `WHERE ride_status = 'completed'`.
4. Group by `station_type`, then `SUM(fare)` for revenue and `COUNT(ride_id)` for the number of rides.

## Reference query

```sql
SELECT
    s.station_type,
    SUM(rd.fare)   AS total_revenue,
    COUNT(rd.ride_id) AS ride_count
FROM rides rd
INNER JOIN stations s
    ON rd.station_id = s.station_id
WHERE rd.ride_status = 'completed'
GROUP BY s.station_type;
```

## Common mistakes

- LEFT JOIN from rides → an extra row with station_type = NULL for stations that do not exist
- Forgets to filter ride_status = 'completed'

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
