# Case Study: Sales Report

This topic adds no new syntax. You use SELECT, WHERE, GROUP BY, JOIN and the functions you know to build a complete sales report for GreenMart, a fictional grocery chain. The goal is to practise the **process**: read the request, understand the data, choose the grain, then write the query.

## 1. The dataset

```
customers (customer_id PK, full_name, city, segment)
products  (product_id PK, product_name, category, unit_price)
orders    (order_id PK, customer_id FK, order_date, channel, status)
order_items (order_id FK, product_id FK, quantity, discount_pct)
```

- Grain of `orders`: one order. Grain of `order_items`: one **line** (one product in one order).
- Revenue is not stored: line revenue = `quantity × unit_price × (100 − discount_pct) / 100`.
- Only orders with `status = 'completed'` count towards revenue.

## 2. A 5-step process

1. **What is the question?** Rewrite the request in your words: "net revenue by category, completed orders only".
2. **What is the grain of the result?** Is one output row a category? a customer? a month × channel?
3. **Which tables, joined on which columns?** Sketch the path: order_items → orders (status) → products (price, category).
4. **What to filter, what to compute?** WHERE for row conditions, GROUP BY on the result grain, HAVING for conditions on groups.
5. **Check.** Compare the sum of the category revenues with the overall revenue; count the rows; verify a few customers by hand.

## 3. The fan-out trap

Joining `orders` with `order_items` repeats each order once per line:

| order_id | status | product_id | quantity |
|---|---|---|---|
| 101 | completed | 3 | 2 |
| 101 | completed | 7 | 1 |
| 102 | completed | 3 | 4 |

- `COUNT(*)` gives 3 (lines), not 2 (orders). Count orders with `COUNT(DISTINCT order_id)`.
- `AVG(line revenue)` is the average **per line**. Average order value (AOV) = total revenue / number of orders.

## 4. Keeping what "does not exist"

Reports often need customers who never bought and cities without orders:

```sql
-- Aggregate first, join second
WITH sales AS (
    SELECT o.customer_id, SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0) AS revenue
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    JOIN products p     ON p.product_id = oi.product_id
    WHERE o.status = 'completed'
    GROUP BY o.customer_id
)
SELECT c.city, COUNT(*) AS customers, COUNT(s.customer_id) AS buyers,
       COALESCE(SUM(s.revenue), 0) AS revenue
FROM customers c
LEFT JOIN sales s ON s.customer_id = c.customer_id
GROUP BY c.city;
```

- The `sales` CTE has one row per buyer, so joining it to `customers` cannot multiply rows.
- `LEFT JOIN` keeps every customer; `COUNT(s.customer_id)` counts buyers only.
- A condition on the right-hand table of a LEFT JOIN goes in `ON`, not in `WHERE`, otherwise the LEFT JOIN becomes an INNER JOIN.

## 5. What does "did not buy" mean?

"No completed order" covers two groups: customers who never ordered, and customers whose orders were all cancelled. Write the condition from the definition:

```sql
WHERE NOT EXISTS (
    SELECT 1 FROM orders x
    WHERE x.customer_id = c.customer_id AND x.status = 'completed'
)
```

## 6. Top N and ties

`ORDER BY revenue DESC, customer_id LIMIT 5`: the extra `customer_id` makes the order unique when two customers have the same revenue. GROUP BY the customer **id**, not the name: two people can share a name.

## Checklist

- Write down the result grain before writing GROUP BY.
- After joining order lines: `COUNT(DISTINCT order_id)` for orders.
- Aggregate in a CTE, then join, when you must keep what "does not exist".
- LEFT JOIN conditions go in `ON`.
- Reconcile the report totals with the overall total.
