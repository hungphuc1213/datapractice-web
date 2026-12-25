-- Problem: sql-811-reconcile-ai-report
-- Tables: orders, ai_report
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

WITH s AS (
    SELECT channel, SUM(amount) AS source_revenue
    FROM orders
    WHERE status = 'completed'
    GROUP BY channel
)
SELECT r.channel, s.source_revenue, r.reported_revenue,
       CASE WHEN s.channel IS NULL THEN 'not in source'
            WHEN ABS(r.reported_revenue - s.source_revenue) <= 0.01 * s.source_revenue THEN 'match'
            ELSE 'mismatch' END AS status
FROM ai_report r
LEFT JOIN s ON s.channel = r.channel
ORDER BY r.channel;
