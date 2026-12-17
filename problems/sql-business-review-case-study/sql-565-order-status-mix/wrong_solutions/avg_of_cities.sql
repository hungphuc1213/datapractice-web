-- Expected verdict: WA
-- Bug: the total row averages the city percentages
-- Bug (vi): dòng tổng lấy trung bình tỉ lệ của các thành phố
WITH x AS (SELECT c.city, COUNT(*) AS orders, ROUND(COUNT(*) FILTER (WHERE o.status = 'delivered') * 100.0 / COUNT(*), 1) AS delivered_pct,
                  ROUND(COUNT(*) FILTER (WHERE o.status = 'cancelled') * 100.0 / COUNT(*), 1) AS cancelled_pct,
                  ROUND(COUNT(*) FILTER (WHERE o.status = 'returned') * 100.0 / COUNT(*), 1) AS returned_pct,
                  COALESCE(SUM(o.amount) FILTER (WHERE o.status IN ('cancelled', 'returned')), 0) AS lost_revenue
           FROM orders o JOIN customers c ON c.customer_id = o.customer_id GROUP BY c.city)
SELECT * FROM (SELECT * FROM x UNION ALL SELECT 'All cities', SUM(orders), ROUND(AVG(delivered_pct), 1), ROUND(AVG(cancelled_pct), 1),
                                               ROUND(AVG(returned_pct), 1), SUM(lost_revenue) FROM x) y
ORDER BY (city = 'All cities'), city;
