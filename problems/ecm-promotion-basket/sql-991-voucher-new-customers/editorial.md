## Approach

1. Rank **all** the orders of a customer by date, then filter the vouchers.
2. The filter must come after the window function, so use a CTE.
3. Everybody's discount is part of the price of the new customers.

## Reference query

```sql
WITH o AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS n FROM orders )
SELECT voucher_code, COUNT(*) AS orders, COUNT(*) FILTER (WHERE n = 1) AS new_customers,
       ROUND(COUNT(*) FILTER (WHERE n = 1) * 100.0 / COUNT(*), 2) AS new_customer_pct,
       ROUND(SUM(discount) * 1.0 / NULLIF(COUNT(*) FILTER (WHERE n = 1), 0), 0) AS cost_per_new_customer
FROM o WHERE voucher_code IS NOT NULL GROUP BY voucher_code ORDER BY voucher_code;
```

## Common mistakes

- ranks only the orders with a voucher, so old customers look new
- uses the order number instead of the date
- ignores the discount given to existing customers

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
