## Approach

1. `DISTINCT ON (parcel_id) … ORDER BY parcel_id, attempt_no DESC` keeps the last row.
2. On that row `attempt_no` is also the number of attempts.
3. Check: delivered + to_return + to_retry = parcels.

## Reference query

```sql
WITH l AS (SELECT DISTINCT ON (parcel_id) parcel_id, hub, attempt_no, outcome FROM attempts ORDER BY parcel_id, attempt_no DESC)
SELECT hub, COUNT(*) AS parcels, COUNT(*) FILTER (WHERE outcome = 'delivered') AS delivered,
       COUNT(*) FILTER (WHERE outcome = 'failed' AND attempt_no = 3) AS to_return, COUNT(*) FILTER (WHERE outcome = 'failed' AND NOT attempt_no = 3) AS to_retry,
       ROUND(AVG(attempt_no), 2) AS attempts_per_parcel
FROM l GROUP BY hub ORDER BY hub;
```

## Common mistakes

- keeps the first attempt instead of the last one
- counts failed attempts, not parcels

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
