-- Expected verdict: WA
-- Bug: churn denominator also counts subscriptions that start during the month
-- Bug (vi): mẫu số churn tính cả thuê bao bắt đầu trong tháng
WITH base AS (
    SELECT m.month_start, COUNT(s.sub_id) AS active_subs, COALESCE(SUM(s.monthly_price), 0) AS mrr,
           COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') AS churned
    FROM months m LEFT JOIN subscriptions s ON s.start_date <= m.month_start AND (s.end_date IS NULL OR s.end_date > m.month_start)
    GROUP BY m.month_start),
newbies AS (
    SELECT m.month_start, COUNT(s.sub_id) AS n FROM months m LEFT JOIN subscriptions s
      ON s.start_date > m.month_start AND s.start_date < m.month_start + INTERVAL '1 month' GROUP BY m.month_start)
SELECT b.month_start, b.active_subs, b.mrr, b.churned, ROUND(b.churned * 100.0 / NULLIF(b.active_subs + n.n, 0), 2) AS churn_rate,
       ROUND(b.mrr::numeric / NULLIF(b.active_subs, 0), 0) AS arpu
FROM base b JOIN newbies n USING (month_start) ORDER BY b.month_start;
