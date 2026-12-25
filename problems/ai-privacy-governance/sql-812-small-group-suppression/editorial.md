## Approach

1. The rule protects people, so count people: COUNT(DISTINCT customer_id).
2. Bring the threshold in with a CROSS JOIN and group by it.
3. Use one identical condition for the value and the flag.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Average spending per customer by city, and hide the small groups.
A small group has fewer than min_customers different customers. Count customers, not purchases.
```

## Reference query

```sql
SELECT p.city, COUNT(DISTINCT p.customer_id) AS customers,
       CASE WHEN COUNT(DISTINCT p.customer_id) >= r.min_customers
            THEN ROUND(SUM(p.amount) * 1.0 / COUNT(DISTINCT p.customer_id), 2) END AS avg_spend,
       COUNT(DISTINCT p.customer_id) < r.min_customers AS is_suppressed
FROM purchases p
CROSS JOIN privacy_rules r
GROUP BY p.city, r.min_customers
ORDER BY p.city;
```

## Common mistakes

- applies the rule to the number of purchases, not customers
- uses > instead of >=, hiding a group of exactly the minimum size, and removes small cities

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
