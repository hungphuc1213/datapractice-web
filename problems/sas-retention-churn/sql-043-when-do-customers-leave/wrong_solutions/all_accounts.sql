-- Expected verdict: WA
-- Bug: divides by all accounts, even those too young to reach the month
-- Bug (vi): chia cho mọi tài khoản, kể cả tài khoản chưa đủ tuổi
WITH m AS (SELECT generate_series(1, 6) AS month_no),
r AS (
    SELECT m.month_no, COUNT(*) AS at_risk,
           COUNT(*) FILTER (WHERE a.months_paid = m.month_no AND a.status = 'churned') AS churned
    FROM m CROSS JOIN accounts a GROUP BY m.month_no
)
SELECT month_no, at_risk, churned, ROUND(churned * 100.0 / at_risk, 1) AS churn_pct,
       ROUND(EXP(SUM(LN(1 - churned * 1.0 / at_risk)) OVER (ORDER BY month_no)) * 100, 1) AS survival_pct
FROM r ORDER BY month_no;
