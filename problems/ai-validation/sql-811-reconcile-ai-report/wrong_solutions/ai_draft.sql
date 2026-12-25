-- Expected verdict: WA
-- Bug: starts from the report, so a channel the report forgot is never checked
-- Bug (vi): xuất phát từ báo cáo nên không bao giờ phát hiện kênh bị báo cáo bỏ quên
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
