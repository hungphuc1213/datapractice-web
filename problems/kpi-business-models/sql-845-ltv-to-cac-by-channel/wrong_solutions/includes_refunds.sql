-- Expected verdict: WA
-- Bug: counts refunded orders as revenue
-- Bug (vi): tính cả đơn bị hoàn tiền vào doanh thu
WITH rev AS (SELECT c.channel, c.customer_id, COALESCE(SUM(o.amount), 0) AS revenue FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id
             GROUP BY c.channel, c.customer_id),
     pc AS (SELECT r.channel, COUNT(*) AS customers, SUM(r.revenue)::numeric / COUNT(*) AS ltv, s.spend::numeric / COUNT(*) AS cac
            FROM rev r JOIN acquisition_spend s ON s.channel = r.channel GROUP BY r.channel, s.spend)
SELECT channel, customers, ROUND(cac, 0) AS cac, ROUND(ltv, 0) AS ltv, ROUND(ltv / cac, 2) AS ltv_cac,
       CASE WHEN ltv / cac >= 3 THEN 'invest' ELSE 'review' END AS decision
FROM pc ORDER BY ltv_cac DESC, channel;
