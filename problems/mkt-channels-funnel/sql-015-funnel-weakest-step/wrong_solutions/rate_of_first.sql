-- Expected verdict: WA
-- Bug: divides by the visits, so the weakest step stays hidden
-- Bug (vi): chia cho số visit nên không thấy bước yếu nhất
WITH s AS (
    SELECT event_type AS step, CASE event_type WHEN 'visit' THEN 1 WHEN 'product' THEN 2 WHEN 'cart' THEN 3 ELSE 4 END AS step_no,
           COUNT(DISTINCT session_id) AS sessions
    FROM events GROUP BY event_type
)
SELECT step_no, step, sessions, ROUND(sessions * 100.0 / NULLIF(FIRST_VALUE(sessions) OVER (ORDER BY step_no), CASE WHEN step_no = 1 THEN sessions END), 1) AS step_rate_pct,
       LAG(sessions) OVER (ORDER BY step_no) - sessions AS lost
FROM s ORDER BY step_no;
