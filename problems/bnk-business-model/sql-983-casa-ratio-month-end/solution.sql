WITH last_day AS (SELECT MAX(balance_date) AS d FROM daily_balances GROUP BY DATE_TRUNC('month', balance_date))
SELECT DATE_TRUNC('month', b.balance_date)::date AS month,
       COALESCE(SUM(b.balance) FILTER (WHERE b.product IN ('current', 'demand_savings')), 0) AS casa_balance, SUM(b.balance) AS total_deposits,
       ROUND(COALESCE(SUM(b.balance) FILTER (WHERE b.product IN ('current', 'demand_savings')), 0) * 100.0 / SUM(b.balance), 2) AS casa_ratio_pct
FROM daily_balances b JOIN last_day l ON l.d = b.balance_date GROUP BY 1 ORDER BY 1;
