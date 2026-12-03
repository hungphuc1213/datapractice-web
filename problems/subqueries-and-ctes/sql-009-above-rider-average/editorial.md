## Approach

1. The comparison value changes for every rider, so use a **correlated** subquery: inside it, `WHERE rd2.rider_id = rd.rider_id` refers to the row of the outer query.
2. The subquery computes that rider's average completed fare; keep the outer rides with `fare >` that average (strictly greater).
3. Show the same average, rounded, as a column (a subquery can also be used in SELECT).
4. Exclude rides with a NULL `rider_id` and filter completed rides both inside and outside.

## Reference query

```sql
SELECT
    rd.ride_id,
    rd.rider_id,
    rd.fare,
    ROUND((
        SELECT AVG(rd2.fare)
        FROM rides rd2
        WHERE rd2.rider_id = rd.rider_id
          AND rd2.ride_status = 'completed'
    ), 2) AS rider_avg_fare
FROM rides rd
WHERE rd.ride_status = 'completed'
  AND rd.rider_id IS NOT NULL
  AND rd.fare > (
        SELECT AVG(rd3.fare)
        FROM rides rd3
        WHERE rd3.rider_id = rd.rider_id
          AND rd3.ride_status = 'completed'
  );
```

## Common mistakes

- Compares with the overall average instead of the rider's own average
- Uses >= → riders with a single ride (fare = average) slip in
- The correlated subquery does not filter ride_status → cancelled rides drag the average

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
