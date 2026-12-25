-- Expected verdict: WA
-- Bug: counts events: a person who opens three products is counted three times
-- Bug (vi): đếm sự kiện: người mở ba sản phẩm bị đếm ba lần
WITH s AS (
    SELECT event_type AS step, CASE event_type WHEN 'visit' THEN 1 WHEN 'product' THEN 2 WHEN 'cart' THEN 3 ELSE 4 END AS step_no,
           COUNT(*) AS sessions
    FROM events GROUP BY event_type
)
SELECT step_no, step, sessions, ROUND(sessions * 100.0 / LAG(sessions) OVER (ORDER BY step_no), 1) AS step_rate_pct,
       LAG(sessions) OVER (ORDER BY step_no) - sessions AS lost
FROM s ORDER BY step_no;
