## Approach

1. Build the empty grid first: the distinct station types `CROSS JOIN report_weeks` gives one row per (type, week).
2. Aggregate completed rides per (station type, week). `DATE_TRUNC('week', ride_date)::date` returns the Monday of the ride's week.
3. `LEFT JOIN` the aggregates onto the grid so empty cells stay, and turn their NULLs into 0 with `COALESCE`.
4. Sort by station type, then week. A ride on the next Monday belongs only to the next week (half-open range).

## Reference query

```sql
WITH station_types AS (
    -- one row per station_type, even if several stations share it
    SELECT DISTINCT station_type
    FROM stations
),
weekly AS (
    -- completed rides per (station_type, Monday-based week)
    SELECT
        s.station_type,
        DATE_TRUNC('week', rd.ride_date)::date AS week_start,
        COUNT(rd.ride_id)                      AS ride_count,
        SUM(rd.fare)                        AS total_revenue
    FROM rides rd
    INNER JOIN stations s
        ON rd.station_id = s.station_id
    WHERE rd.ride_status = 'completed'
    GROUP BY s.station_type, DATE_TRUNC('week', rd.ride_date)::date
)
SELECT
    c.station_type,
    w.week_start,
    COALESCE(wk.ride_count, 0)     AS ride_count,
    COALESCE(wk.total_revenue, 0) AS total_revenue
FROM station_types c
CROSS JOIN report_weeks w          -- every station_type x every report week
LEFT JOIN weekly wk
    ON wk.station_type = c.station_type
   AND wk.week_start = w.week_start
ORDER BY c.station_type, w.week_start;
```

## Common mistakes

- ride_date BETWEEN week_start AND week_start + 7 → a ride on the next Monday is counted in two weeks
- COUNT(*) after the LEFT JOIN → an empty station_type-week cell gets ride_count = 1 instead of 0
- ride_status = 'completed' in WHERE after the LEFT JOIN → empty cells (and station types without completed rides) disappear

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
