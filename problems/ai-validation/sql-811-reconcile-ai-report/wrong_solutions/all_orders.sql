-- Expected verdict: WA
-- Bug: includes cancelled orders in the source
-- Bug (vi): tính cả đơn đã hủy vào nguồn
WITH s AS (SELECT channel, SUM(amount) AS source_revenue FROM orders GROUP BY channel)
SELECT COALESCE(s.channel, r.channel) AS channel, s.source_revenue, r.reported_revenue,
       CASE WHEN r.channel IS NULL THEN 'missing in report' WHEN s.channel IS NULL THEN 'not in source'
            WHEN ABS(r.reported_revenue - s.source_revenue) <= 0.01 * s.source_revenue THEN 'match' ELSE 'mismatch' END AS status
FROM s FULL JOIN ai_report r ON r.channel = s.channel ORDER BY channel;
