## Approach

1. Both tables have the same columns, so stack them vertically with a set operator.
2. Add a constant column in each SELECT to remember the source: `'app' AS channel` and `'kiosk' AS channel`.
3. Use `UNION ALL`, which keeps every row. `UNION` removes duplicates, and identical rows here are different real rentals.

## Reference query

```sql
SELECT station_id, rent_date, fare, 'app' AS channel
FROM app_rentals

UNION ALL

SELECT station_id, rent_date, fare, 'kiosk' AS channel
FROM kiosk_rentals;
```

## Common mistakes

- UNION (DISTINCT) → identical rentals inside the same table are lost

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
