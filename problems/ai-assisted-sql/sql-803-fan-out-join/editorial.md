## Approach

1. Check the grain after each join: two items × two payments = four rows for one order.
2. Aggregate items and payments to one row per order first.
3. Join the two summaries to orders, then group by channel.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Give me the number of orders, the ordered value and the paid amount per channel.
An order can have several rows in order_items and several rows in payments. Aggregate each table to one row per order before joining.
```

## Reference query

```sql
WITH i AS (
    SELECT order_id, SUM(quantity * unit_price) AS ordered_value
    FROM order_items
    GROUP BY order_id
),
p AS (
    SELECT order_id, SUM(amount) AS paid_amount
    FROM payments
    GROUP BY order_id
)
SELECT o.channel, COUNT(*) AS orders, SUM(i.ordered_value) AS ordered_value, SUM(p.paid_amount) AS paid_amount
FROM orders o
LEFT JOIN i ON i.order_id = o.order_id
LEFT JOIN p ON p.order_id = o.order_id
GROUP BY o.channel
ORDER BY ordered_value DESC, o.channel;
```

## Common mistakes

- joins items and payments directly, so each multiplies the other (fan-out)
- hides the fan-out with SUM(DISTINCT), which drops equal amounts

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
