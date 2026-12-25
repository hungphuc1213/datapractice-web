-- Problem: sql-814-ai-assistant-roi
-- Tables: ai_tasks, cost_settings
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

WITH s AS (
    SELECT task_type, rework_min, manual_min - ai_min - review_min - rework_min AS saved_min
    FROM ai_tasks
)
SELECT s.task_type, COUNT(*) AS tasks, ROUND(SUM(s.saved_min) / 60.0, 2) AS net_hours,
       ROUND(SUM(s.saved_min) / 60.0 * c.hourly_cost - c.licence_cost, 0) AS net_value,
       ROUND(COUNT(s.rework_min) * 100.0 / COUNT(*), 2) AS rework_rate
FROM s
CROSS JOIN cost_settings c
GROUP BY s.task_type, c.hourly_cost, c.licence_cost
ORDER BY net_value DESC, s.task_type;
