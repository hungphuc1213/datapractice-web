-- Expected verdict: WA
-- Bug: No calendar -> months without sales are missing and LAG compares with an older month
-- Bug (vi): Không có lịch → thiếu các tháng không có doanh số và LAG so với một tháng cũ hơn
WITH monthly_revenue AS (
    SELECT track, DATE_TRUNC('month', enrolled_on)::date AS month_start, SUM(paid_amount) AS revenue
    FROM enrollments
    WHERE status = 'paid'
    GROUP BY track, DATE_TRUNC('month', enrolled_on)::date
),
with_prev AS (
    SELECT track, month_start, revenue,
           LAG(revenue) OVER (PARTITION BY track ORDER BY month_start) AS prev_month_revenue
    FROM monthly_revenue
)
SELECT track, TO_CHAR(month_start, 'YYYY-MM') AS month, revenue, prev_month_revenue,
       revenue - prev_month_revenue AS mom_change
FROM with_prev;
