-- Expected verdict: WA
-- Bug: uses > at the limits
-- Bug (vi): dùng > tại các ngưỡng
WITH r AS (SELECT CASE WHEN d.confidence <= p.review_min THEN 'manual' WHEN d.confidence > p.auto_min AND d.amount <= p.review_amount THEN 'auto' ELSE 'review' END AS route, d.amount, d.is_correct
           FROM ai_decisions d CROSS JOIN routing_rules p)
SELECT route, COUNT(*) AS cases, SUM(amount) AS amount, ROUND(COUNT(*) FILTER (WHERE NOT is_correct) * 100.0 / COUNT(*), 2) AS error_rate FROM r GROUP BY route ORDER BY route;
