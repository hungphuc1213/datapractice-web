-- Expected verdict: WA
-- Bug: `end_date > month_start` without `IS NULL`: still-active subscriptions disappear
-- Bug (vi): `end_date > month_start` thiếu `IS NULL`: thuê bao còn đang dùng bị mất
SELECT m.month_start, COUNT(s.sub_id) AS active_subs, COALESCE(SUM(s.monthly_price), 0) AS mrr,
       COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') AS churned,
       ROUND(COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') * 100.0 / NULLIF(COUNT(s.sub_id), 0), 2) AS churn_rate,
       ROUND(SUM(s.monthly_price)::numeric / NULLIF(COUNT(s.sub_id), 0), 0) AS arpu
FROM months m LEFT JOIN subscriptions s ON s.start_date <= m.month_start AND s.end_date > m.month_start
GROUP BY m.month_start ORDER BY m.month_start;
