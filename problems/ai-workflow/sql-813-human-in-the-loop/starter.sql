-- Problem: sql-813-human-in-the-loop
-- Tables: ai_decisions, routing_rules
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

WITH r AS (
    SELECT CASE WHEN d.confidence >= p.auto_min THEN 'auto'
                WHEN d.confidence >= p.review_min OR d.amount >= p.review_amount THEN 'review'
                ELSE 'manual' END AS route,
           d.amount, d.is_correct
    FROM ai_decisions d
    CROSS JOIN routing_rules p
)
SELECT route, COUNT(*) AS cases, SUM(amount) AS amount,
       ROUND(COUNT(*) FILTER (WHERE NOT is_correct) * 100.0 / COUNT(*), 2) AS error_rate
FROM r
GROUP BY route
ORDER BY route;
