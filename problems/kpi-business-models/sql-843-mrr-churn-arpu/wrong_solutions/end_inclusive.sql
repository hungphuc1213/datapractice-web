-- Expected verdict: WA
-- Bug: treats the end date as still active (`end_date >= month_start`)
-- Bug (vi): coi ngày hủy vẫn còn hiệu lực (`end_date >= month_start`)
SELECT m.month_start, COUNT(s.sub_id) AS active_subs, COALESCE(SUM(s.monthly_price), 0) AS mrr,
       COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') AS churned,
       ROUND(COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') * 100.0 / NULLIF(COUNT(s.sub_id), 0), 2) AS churn_rate,
       ROUND(SUM(s.monthly_price)::numeric / NULLIF(COUNT(s.sub_id), 0), 0) AS arpu
FROM months m LEFT JOIN subscriptions s ON s.start_date <= m.month_start AND (s.end_date IS NULL OR s.end_date >= m.month_start)
GROUP BY m.month_start ORDER BY m.month_start;
