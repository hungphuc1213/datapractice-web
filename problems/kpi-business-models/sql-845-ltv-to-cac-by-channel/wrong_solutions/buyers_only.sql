-- Expected verdict: WA
-- Bug: LTV averaged over buyers only (customers without paid orders dropped)
-- Bug (vi): LTV chỉ tính trung bình trên khách có mua (bỏ khách không có đơn paid)
WITH rev AS (SELECT c.channel, c.customer_id, SUM(o.amount) AS revenue FROM customers c JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'paid'
             GROUP BY c.channel, c.customer_id),
     n AS (SELECT channel, COUNT(*) AS customers FROM customers GROUP BY channel),
     pc AS (SELECT n.channel, n.customers, s.spend::numeric / n.customers AS cac, (SELECT AVG(revenue) FROM rev WHERE rev.channel = n.channel) AS ltv
            FROM n JOIN acquisition_spend s ON s.channel = n.channel)
SELECT channel, customers, ROUND(cac, 0) AS cac, ROUND(ltv, 0) AS ltv, ROUND(ltv / cac, 2) AS ltv_cac,
       CASE WHEN ltv / cac >= 3 THEN 'invest' ELSE 'review' END AS decision
FROM pc ORDER BY ltv_cac DESC NULLS LAST, channel;
