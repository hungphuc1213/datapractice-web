-- Expected verdict: WA
-- Bug: ranks across all quarters instead of within each quarter
-- Bug (vi): xếp hạng trên mọi quý thay vì trong từng quý
WITH q AS (SELECT DATE_TRUNC('quarter', o.order_date)::date AS quarter_start, c.city, SUM(o.amount) AS revenue FROM orders o
           JOIN customers c ON c.customer_id = o.customer_id WHERE o.status = 'delivered' GROUP BY 1, 2),
     r AS (SELECT *, DENSE_RANK() OVER (ORDER BY revenue DESC) AS city_rank FROM q)
SELECT quarter_start, city, revenue, city_rank FROM r WHERE city_rank <= 2 ORDER BY quarter_start, city_rank, city;
