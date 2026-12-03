## Approach

1. Select (`rider_id`, `unlock_date`) from each table, filtering January 2026 in **both** SELECTs (`BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'`).
2. Combine with `UNION` (not UNION ALL): it removes duplicate pairs, both inside one table and across the two tables.
3. A WHERE only applies to its own SELECT, so a filter written once at the end would leave the other table unfiltered.

## Reference query

```sql
SELECT rider_id, unlock_date
FROM app_unlocks
WHERE unlock_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'

UNION

SELECT rider_id, unlock_date
FROM card_unlocks
WHERE unlock_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31';
```

## Common mistakes

- Unlock_date < '2026-01-31' → the last day of the month is lost
- WHERE only on the second SELECT → app unlocks outside January leak in
- UNION ALL → duplicate rows remain

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
