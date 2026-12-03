-- Expected verdict: WA
-- Bug: Forgets status = 'paid' -> refunded enrollments are counted as revenue
-- Bug (vi): Quên status = 'paid' → lượt ghi danh bị hoàn tiền bị tính vào doanh thu
WITH paid_enrollments AS (
    SELECT track, DATE_TRUNC('month', enrolled_on)::date AS month_start, paid_amount
    FROM enrollments
),
calendar AS (
    SELECT gs::date AS month_start
    FROM generate_series((SELECT MIN(month_start) FROM paid_enrollments),
                         (SELECT MAX(month_start) FROM paid_enrollments), INTERVAL '1 month') AS gs
),
tracks AS (SELECT DISTINCT track FROM paid_enrollments),
monthly_revenue AS (
    SELECT t.track, cal.month_start, COALESCE(SUM(pe.paid_amount), 0) AS revenue
    FROM tracks t CROSS JOIN calendar cal
    LEFT JOIN paid_enrollments pe ON pe.track = t.track AND pe.month_start = cal.month_start
    GROUP BY t.track, cal.month_start
),
with_prev AS (
    SELECT track, month_start, revenue,
           LAG(revenue) OVER (PARTITION BY track ORDER BY month_start) AS prev_month_revenue
    FROM monthly_revenue
)
SELECT track, TO_CHAR(month_start, 'YYYY-MM') AS month, revenue, prev_month_revenue,
       revenue - prev_month_revenue AS mom_change
FROM with_prev;
