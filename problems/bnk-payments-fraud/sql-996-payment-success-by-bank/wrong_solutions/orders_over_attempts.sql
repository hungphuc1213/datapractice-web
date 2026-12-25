-- Expected verdict: WA
-- Bug: divides orders by attempts
-- Bug (vi): chia số đơn cho số lần thử
SELECT bank, COUNT(*) AS attempts, ROUND(COUNT(*) FILTER (WHERE status = 'success') * 100.0 / COUNT(*), 2) AS success_rate_pct,
       ROUND(COUNT(*) FILTER (WHERE failure_reason IN ('timeout', 'system_error')) * 100.0 / COUNT(*), 2) AS technical_fail_pct,
       ROUND(COUNT(DISTINCT order_id) FILTER (WHERE status = 'success') * 100.0 / COUNT(*), 2) AS order_success_pct
FROM payments GROUP BY bank ORDER BY success_rate_pct, bank;
