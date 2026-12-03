## Approach

1. Step 1 in a CTE: revenue per station = `SUM(fare)` of completed rides, joined to `stations` so unknown stations are dropped.
2. Step 2: compare each station with the average of those revenues: `WHERE revenue > (SELECT AVG(revenue) FROM station_revenue)`.
3. The average must be over **station revenues**, not over single ride fares: those are two different aggregation levels.

## Reference query

```sql
WITH station_revenue AS (
    SELECT
        s.station_id,
        s.station_name,
        SUM(rd.fare) AS revenue
    FROM rides rd
    INNER JOIN stations s
        ON rd.station_id = s.station_id
    WHERE rd.ride_status = 'completed'
    GROUP BY s.station_id, s.station_name
)

SELECT
    station_id,
    station_name,
    revenue
FROM station_revenue
WHERE revenue > (SELECT AVG(revenue) FROM station_revenue);
```

## Common mistakes

- Average computed from rides without joining stations → unknown stations skew the average
- Compares station revenue with the average of a single ride (wrong aggregation level)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
