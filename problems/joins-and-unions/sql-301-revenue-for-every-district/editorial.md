## Approach

1. Every district must appear, so `districts` has to be the preserved side of an outer join: `rides JOIN stations ... RIGHT JOIN districts` (or the same chain written with LEFT JOINs starting from districts).
2. Put the completed-status filter in the ON clause of the inner part; in WHERE it would remove districts without completed rides.
3. Group by `district_id` (two districts can share a name).
4. `COUNT(DISTINCT s.station_id)` counts stations with at least one completed ride; `COUNT(rd.ride_id)` and `COALESCE(SUM(rd.fare), 0)` give 0 for empty districts.

## Reference query

```sql
SELECT
    d.district_id,
    d.district_name,
    COUNT(DISTINCT s.station_id)  AS station_count,
    COUNT(rd.ride_id)                AS ride_count,
    COALESCE(SUM(rd.fare), 0)     AS total_revenue
FROM rides rd
INNER JOIN stations s
    ON rd.station_id = s.station_id
   AND rd.ride_status = 'completed'        -- filter before the outer join, not in WHERE
RIGHT JOIN districts d        -- keeps every district, even without completed rides
    ON s.district_id = d.district_id
GROUP BY d.district_id, d.district_name;
```

## Common mistakes

- districts LEFT JOIN stations LEFT JOIN rides, then COUNT(DISTINCT s.station_id) → also counts stations with no completed ride
- rides LEFT JOIN stations LEFT JOIN districts → empty districts are lost and unmappable rides form a NULL district row
- Puts ride_status = 'completed' in WHERE after the RIGHT JOIN → districts without completed rides disappear

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
