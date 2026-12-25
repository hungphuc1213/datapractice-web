-- Expected verdict: WA
-- Bug: a NULL rework makes the saving NULL, so successful tasks are left out of the sum
-- Bug (vi): rework NULL khiến số phút tiết kiệm thành NULL nên các việc làm tốt bị loại khỏi tổng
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
