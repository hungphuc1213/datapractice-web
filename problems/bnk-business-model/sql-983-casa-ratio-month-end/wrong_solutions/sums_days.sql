-- Expected verdict: WA
-- Bug: adds the balances of several days: a balance is a stock, not a flow
-- Bug (vi): cộng số dư nhiều ngày: số dư là số thời điểm, không phải số phát sinh
SELECT DATE_TRUNC('month', balance_date)::date AS month, COALESCE(SUM(balance) FILTER (WHERE product <> 'term'), 0) AS casa_balance, SUM(balance) AS total_deposits,
       ROUND(COALESCE(SUM(balance) FILTER (WHERE product <> 'term'), 0) * 100.0 / SUM(balance), 2) AS casa_ratio_pct
FROM daily_balances GROUP BY 1 ORDER BY 1;
