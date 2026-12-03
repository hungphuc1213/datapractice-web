## Approach

1. First compute the average fare of completed rides in a scalar subquery: `(SELECT AVG(fare) FROM rides WHERE ride_status = 'completed')`.
2. In the outer query keep completed rides whose fare is greater than that value.
3. The status filter is needed in **both** places: inside the subquery (cancelled rides must not change the average) and outside (they must not be returned).

## Reference query

```sql
SELECT
    ride_id,
    rider_id,
    fare
FROM rides
WHERE ride_status = 'completed'
  AND fare > (
        SELECT AVG(fare)
        FROM rides
        WHERE ride_status = 'completed'
  );
```

## Common mistakes

- Average over every ride (cancelled/refunded included)
- Forgets the ride_status filter in the outer query → cancelled rides leak in

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
