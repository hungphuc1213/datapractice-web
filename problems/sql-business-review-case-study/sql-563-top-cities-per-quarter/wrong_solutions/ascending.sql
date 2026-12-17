-- Expected verdict: WA
-- Bug: ranks the smallest revenue first
-- Bug (vi): xếp doanh thu nhỏ nhất lên đầu
WITH q AS (SELECT DATE_TRUNC('quarter', o.order_date)::date AS quarter_start, c.city, SUM(o.amount) AS revenue FROM orders o
           JOIN customers c ON c.customer_id = o.customer_id WHERE o.status = 'delivered' GROUP BY 1, 2),
     r AS (SELECT *, DENSE_RANK() OVER (PARTITION BY quarter_start ORDER BY revenue) AS city_rank FROM q)
SELECT quarter_start, city, revenue, city_rank FROM r WHERE city_rank <= 2 ORDER BY quarter_start, city_rank, city;
