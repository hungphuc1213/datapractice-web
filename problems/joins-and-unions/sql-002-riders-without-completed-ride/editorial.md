## Approach

1. Start from **all** riders and `LEFT JOIN` their rides, so riders with no matching ride are kept (their ride columns become NULL).
2. Put `ride_status = 'completed'` in the **ON** clause: only completed rides are allowed to match.
3. Keep the riders that found no match at all: `WHERE rd.ride_id IS NULL` (an anti-join).
4. Do not use `NOT IN (SELECT rider_id FROM rides)`: `rides.rider_id` contains NULL, and NOT IN against a NULL returns no rows.

## Reference query

```sql
SELECT
    p.rider_id,
    p.rider_name
FROM riders p
LEFT JOIN rides rd
    ON p.rider_id = rd.rider_id
   AND rd.ride_status = 'completed'   -- filter in ON, not WHERE, to keep riders without completed ride
WHERE rd.ride_id IS NULL;
```

## Common mistakes

- Ignores ride_status → misses riders who only have cancelled/refunded rides
- NOT IN with a subquery that returns NULL → 0 rows as soon as one rider_id is NULL
- Puts ride_status = 'completed' in WHERE after the LEFT JOIN → always 0 rows

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
