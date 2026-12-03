## Approach

1. CTE 1: total completed fare per rider (ignore NULL `rider_id`).
2. CTE 2: join rider names and rank with `RANK() OVER (ORDER BY total_fare DESC)`.
3. `RANK` gives equal totals the same rank and skips the next number (1, 2, 2, 4); `DENSE_RANK` would not skip, and `ROW_NUMBER` would break ties arbitrarily.
4. Keep `fare_rank <= 3`. Do not use `LIMIT 3`: tied riders at rank 3 would be cut off.

## Reference query

```sql
WITH rider_fares AS (
    SELECT
        rider_id,
        SUM(fare) AS total_fare
    FROM rides
    WHERE ride_status = 'completed'
      AND rider_id IS NOT NULL
    GROUP BY rider_id
),

ranked_riders AS (
    SELECT
        rf.rider_id,
        p.rider_name,
        rf.total_fare,
        RANK() OVER (ORDER BY rf.total_fare DESC) AS fare_rank
    FROM rider_fares rf
    INNER JOIN riders p
        ON rf.rider_id = p.rider_id
)

SELECT
    rider_id,
    rider_name,
    total_fare,
    fare_rank
FROM ranked_riders
WHERE fare_rank <= 3;
```

## Common mistakes

- DENSE_RANK → too many riders at rank 3 when there is a tie above
- ORDER BY ... LIMIT 3 → riders tied at rank 3 are cut off
- ROW_NUMBER → tied riders are cut off

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
