-- Expected verdict: WA
-- Bug: ignores the discount given to existing customers
-- Bug (vi): bỏ qua tiền giảm cho khách cũ
WITH o AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS n FROM orders )
SELECT voucher_code, COUNT(*) AS orders, COUNT(*) FILTER (WHERE n = 1) AS new_customers,
       ROUND(COUNT(*) FILTER (WHERE n = 1) * 100.0 / COUNT(*), 2) AS new_customer_pct,
       ROUND(SUM(discount) FILTER (WHERE n = 1) * 1.0 / NULLIF(COUNT(*) FILTER (WHERE n = 1), 0), 0) AS cost_per_new_customer
FROM o WHERE voucher_code IS NOT NULL GROUP BY voucher_code ORDER BY voucher_code;
