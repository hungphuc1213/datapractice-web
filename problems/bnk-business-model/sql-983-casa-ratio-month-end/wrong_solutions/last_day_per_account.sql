-- Expected verdict: WA
-- Bug: takes the last day of each account, so closed accounts still count
-- Bug (vi): lấy ngày cuối của từng tài khoản nên tài khoản đã đóng vẫn bị tính
WITH x AS (SELECT DISTINCT ON (account_id, DATE_TRUNC('month', balance_date)) DATE_TRUNC('month', balance_date)::date AS month, product, balance
           FROM daily_balances ORDER BY account_id, DATE_TRUNC('month', balance_date), balance_date DESC)
SELECT month, COALESCE(SUM(balance) FILTER (WHERE product <> 'term'), 0) AS casa_balance, SUM(balance) AS total_deposits,
       ROUND(COALESCE(SUM(balance) FILTER (WHERE product <> 'term'), 0) * 100.0 / SUM(balance), 2) AS casa_ratio_pct FROM x GROUP BY month ORDER BY month;
