## Approach

1. Compute the days late once in a CTE.
2. Check that the three buckets add up to `open_orders`.

## Reference query

```sql
WITH o AS (SELECT hub, DATE '2026-06-30' - promised_date AS late FROM orders WHERE status = 'in_transit')
SELECT hub, COUNT(*) AS open_orders, COUNT(*) FILTER (WHERE late <= 0) AS not_late, COUNT(*) FILTER (WHERE late > 0 AND late <= 3) AS late_1_3,
       COUNT(*) FILTER (WHERE late > 3) AS late_over_3, ROUND(COUNT(*) FILTER (WHERE late > 0) * 100.0 / COUNT(*), 2) AS late_pct
FROM o GROUP BY hub ORDER BY late_pct DESC, hub;
```

## Common mistakes

- keeps cancelled orders in the backlog
- loses the orders promised for today: the buckets do not add up

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
