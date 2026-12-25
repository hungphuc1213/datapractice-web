-- Expected verdict: WA
-- Bug: uses the order number instead of the date
-- Bug (vi): dùng mã đơn thay cho ngày đặt
WITH o AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_id) AS n FROM orders )
SELECT voucher_code, COUNT(*) AS orders, COUNT(*) FILTER (WHERE n = 1) AS new_customers,
       ROUND(COUNT(*) FILTER (WHERE n = 1) * 100.0 / COUNT(*), 2) AS new_customer_pct,
       ROUND(SUM(discount) * 1.0 / NULLIF(COUNT(*) FILTER (WHERE n = 1), 0), 0) AS cost_per_new_customer
FROM o WHERE voucher_code IS NOT NULL GROUP BY voucher_code ORDER BY voucher_code;
