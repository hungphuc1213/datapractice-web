## Approach

1. Put both time conditions into the `ON` part of a `LEFT JOIN`.
2. Number the contacts from the start and from the end, and count them.
3. Check: each of the three columns adds up to the total of `orders` (up to rounding).

## Reference query

```sql
WITH t AS (
    SELECT o.order_id, o.amount, COALESCE(p.channel, 'Direct') AS channel,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at DESC, p.touch_id DESC) AS from_last,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at, p.touch_id) AS from_first,
           COUNT(*) OVER (PARTITION BY o.order_id) AS n
    FROM orders o LEFT JOIN touchpoints p ON p.customer_id = o.customer_id AND p.touched_at <= o.ordered_at AND p.touched_at > o.ordered_at - INTERVAL '7 days'
)
SELECT channel, COALESCE(SUM(amount) FILTER (WHERE from_last = 1), 0) AS last_click, COALESCE(SUM(amount) FILTER (WHERE from_first = 1), 0) AS first_click,
       ROUND(SUM(amount * 1.0 / n), 0) AS linear
FROM t GROUP BY channel ORDER BY channel;
```

## Common mistakes

- also counts contacts after the purchase, which cannot have caused it
- an inner join drops the orders without a contact, so the total is too small
- gives the full amount to every contact: the same sale is counted several times

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
