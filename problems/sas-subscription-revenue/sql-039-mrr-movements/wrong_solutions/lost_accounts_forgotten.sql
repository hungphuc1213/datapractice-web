-- Expected verdict: WA
-- Bug: starts from the accounts that pay this month, so churn is always 0
-- Bug (vi): xuất phát từ các tài khoản đang trả tiền trong tháng nên churn luôn bằng 0
WITH months AS (SELECT generate_series(DATE '2026-02-01', DATE '2026-06-01', INTERVAL '1 month')::date AS month),
firsts AS (SELECT account, MIN(month) AS first_month FROM account_mrr GROUP BY account),
pairs AS (
    SELECT m.month, f.first_month, COALESCE(p.mrr, 0) AS before, COALESCE(c.mrr, 0) AS after
    FROM months m CROSS JOIN firsts f
    LEFT JOIN account_mrr p ON p.account = f.account AND p.month = (m.month - INTERVAL '1 month')::date
    JOIN account_mrr c ON c.account = f.account AND c.month = m.month
)
SELECT month, COALESCE(SUM(after) FILTER (WHERE before = 0 AND first_month = month), 0) AS new_mrr,
       COALESCE(SUM(after) FILTER (WHERE before = 0 AND first_month < month), 0) AS reactivation_mrr,
       COALESCE(SUM(after - before) FILTER (WHERE before > 0 AND after > before), 0) AS expansion_mrr,
       COALESCE(SUM(before - after) FILTER (WHERE after > 0 AND after < before), 0) AS contraction_mrr,
       COALESCE(SUM(before) FILTER (WHERE before > 0 AND after = 0), 0) AS churned_mrr,
       SUM(after - before) AS net_new_mrr
FROM pairs GROUP BY month ORDER BY month;
