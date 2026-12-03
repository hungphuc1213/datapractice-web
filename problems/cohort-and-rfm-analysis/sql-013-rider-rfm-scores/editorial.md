## Approach

1. Clean first: completed rides with a known rider only. Every later step uses this CTE.
2. Snapshot date = latest valid ride date + 1 (`MAX(ride_date) + 1`); do not use CURRENT_DATE, the data is historical.
3. Per rider: recency = snapshot - latest ride (DATE - DATE gives days), frequency = distinct rides, monetary = total fare.
4. Score 1–5 with `NTILE(5)`. Recency is ordered DESC (a recent rider has small recency and must get 5); `rider_id` breaks ties so the result is deterministic. Concatenate the three scores into `rfm_code`.

## Reference query

```sql
WITH valid_rides AS (
    SELECT
        ride_id,
        rider_id,
        ride_date,
        fare
    FROM rides
    WHERE ride_status = 'completed'
      AND rider_id IS NOT NULL
),

snapshot AS (
    SELECT MAX(ride_date) + 1 AS snapshot_date   -- DATE + INTEGER = DATE
    FROM valid_rides
),

rfm_raw AS (
    SELECT
        v.rider_id,
        s.snapshot_date - MAX(v.ride_date) AS recency_days,   -- DATE - DATE = INTEGER days
        COUNT(DISTINCT v.ride_id)          AS frequency,
        SUM(v.fare)                     AS monetary
    FROM valid_rides v
    CROSS JOIN snapshot s
    GROUP BY v.rider_id, s.snapshot_date
),

rfm_score AS (
    SELECT
        *,
        NTILE(5) OVER (ORDER BY recency_days DESC, rider_id ASC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC, rider_id ASC)     AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC, rider_id ASC)      AS m_score
    FROM rfm_raw
)

SELECT
    rider_id,
    recency_days,
    frequency,
    monetary,
    r_score,
    f_score,
    m_score,
    CAST(r_score AS TEXT) || CAST(f_score AS TEXT) || CAST(m_score AS TEXT) AS rfm_code
FROM rfm_score;
```

## Common mistakes

- Does not filter ride_status → cancelled/refunded rides leak into R, F and M
- Orders recency ascending → the most recent riders get score 1 (reversed)
- Snapshot_date = MAX(ride_date) (forgets + 1 day) → recency is off by one

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
