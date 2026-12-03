## Approach

1. Keep Brightwater trips only.
2. Build the label with `CASE WHEN ... THEN ... END`, checking the NULL case first: no duration means 'Not Completed'.
3. Then compare duration with the ETA: shorter is 'Early', longer is 'Late', otherwise 'On Time'.
4. The size of the gap is the absolute difference: `ABS(duration_min - eta_min)` (NULL for trips that were not completed).

## Reference query

```sql
SELECT
    trip_id,
    service_tier,
    status,
    CASE
        WHEN duration_min IS NULL THEN 'Not Completed'
        WHEN duration_min < eta_min THEN 'Early'
        WHEN duration_min > eta_min THEN 'Late'
        ELSE 'On Time'
    END                           AS punctuality,
    ABS(duration_min - eta_min)   AS eta_gap_min
FROM trips
WHERE city = 'Brightwater';
```

## Common mistakes

- No NULL branch → non-completed trips fall into ELSE 'On Time'
- Gap without ABS → negative values for early trips
- >= for Late → on-time trips are labelled Late

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
