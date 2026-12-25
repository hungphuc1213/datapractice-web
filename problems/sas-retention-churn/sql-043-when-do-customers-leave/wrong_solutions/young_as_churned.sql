-- Expected verdict: WA
-- Bug: treats active accounts as lost when their history ends
-- Bug (vi): coi tài khoản đang hoạt động là đã rời đi khi lịch sử kết thúc
WITH m AS (SELECT generate_series(1, 6) AS month_no),
r AS (
    SELECT m.month_no, COUNT(*) FILTER (WHERE a.months_paid >= m.month_no) AS at_risk,
           COUNT(*) FILTER (WHERE a.months_paid = m.month_no) AS churned
    FROM m CROSS JOIN accounts a GROUP BY m.month_no
)
SELECT month_no, at_risk, churned, ROUND(churned * 100.0 / at_risk, 1) AS churn_pct,
       ROUND(EXP(SUM(LN(1 - churned * 1.0 / at_risk)) OVER (ORDER BY month_no)) * 100, 1) AS survival_pct
FROM r ORDER BY month_no;
