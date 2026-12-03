-- Expected verdict: WA
-- Bug: retained = active in any earlier month (no resurrected users)
-- Bug (vi): retained = từng hoạt động ở bất kỳ tháng nào trước đó (không có resurrected)
WITH a AS (SELECT user_id, month, MIN(month) OVER (PARTITION BY user_id) AS first_month FROM monthly_active),
     months AS (SELECT DISTINCT month FROM monthly_active),
     s AS (SELECT month, COUNT(*) AS mau, COUNT(*) FILTER (WHERE month = first_month) AS new_users,
                  COUNT(*) FILTER (WHERE month > first_month) AS retained, 0::bigint AS resurrected FROM a GROUP BY month),
     ch AS (SELECT m.month, COUNT(p.user_id) AS churned FROM months m LEFT JOIN monthly_active p ON p.month = (m.month - INTERVAL '1 month')::date
            LEFT JOIN monthly_active c ON c.user_id = p.user_id AND c.month = m.month WHERE c.user_id IS NULL GROUP BY m.month)
SELECT s.month, s.mau, s.new_users, s.retained, s.resurrected, COALESCE(ch.churned, 0) AS churned
FROM s LEFT JOIN ch USING (month) WHERE s.month > (SELECT MIN(month) FROM monthly_active) ORDER BY s.month;
