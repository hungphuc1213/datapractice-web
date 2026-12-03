-- Expected verdict: WA
-- Bug: users coming back after a gap are counted as new
-- Bug (vi): người quay lại sau thời gian vắng bị tính là người mới
WITH a AS (SELECT user_id, month, LAG(month) OVER (PARTITION BY user_id ORDER BY month) AS prev_active FROM monthly_active),
     months AS (SELECT DISTINCT month FROM monthly_active),
     s AS (SELECT month, COUNT(*) AS mau, COUNT(*) FILTER (WHERE prev_active IS NULL OR prev_active < (month - INTERVAL '1 month')::date) AS new_users,
                  COUNT(*) FILTER (WHERE prev_active = (month - INTERVAL '1 month')::date) AS retained, 0::bigint AS resurrected
           FROM a GROUP BY month),
     ch AS (SELECT m.month, COUNT(p.user_id) AS churned FROM months m LEFT JOIN monthly_active p ON p.month = (m.month - INTERVAL '1 month')::date
            LEFT JOIN monthly_active c ON c.user_id = p.user_id AND c.month = m.month WHERE c.user_id IS NULL GROUP BY m.month)
SELECT s.month, s.mau, s.new_users, s.retained, s.resurrected, COALESCE(ch.churned, 0) AS churned
FROM s LEFT JOIN ch USING (month) WHERE s.month > (SELECT MIN(month) FROM monthly_active) ORDER BY s.month;
