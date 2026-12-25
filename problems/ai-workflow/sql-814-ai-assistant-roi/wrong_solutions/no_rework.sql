-- Expected verdict: WA
-- Bug: ignores the rework time
-- Bug (vi): bỏ qua thời gian làm lại
SELECT s.task_type, COUNT(*) AS tasks, ROUND(SUM(s.manual_min - s.ai_min - s.review_min) / 60.0, 2) AS net_hours,
       ROUND(SUM(s.manual_min - s.ai_min - s.review_min) / 60.0 * c.hourly_cost - c.licence_cost, 0) AS net_value, ROUND(COUNT(s.rework_min) * 100.0 / COUNT(*), 2) AS rework_rate
FROM ai_tasks s CROSS JOIN cost_settings c GROUP BY s.task_type, c.hourly_cost, c.licence_cost ORDER BY net_value DESC, s.task_type;
