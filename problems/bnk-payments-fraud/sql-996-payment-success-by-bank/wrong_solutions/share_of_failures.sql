-- Expected verdict: WA
-- Bug: divides technical failures by failures, not by attempts
-- Bug (vi): chia lỗi hệ thống cho số lần thất bại thay vì mọi lần thử
SELECT bank, COUNT(*) AS attempts, ROUND(COUNT(*) FILTER (WHERE status = 'success') * 100.0 / COUNT(*), 2) AS success_rate_pct,
       ROUND(COUNT(*) FILTER (WHERE failure_reason IN ('timeout', 'system_error')) * 100.0 / NULLIF(COUNT(*) FILTER (WHERE status = 'failed'), 0), 2) AS technical_fail_pct,
       ROUND(COUNT(DISTINCT order_id) FILTER (WHERE status = 'success') * 100.0 / COUNT(DISTINCT order_id), 2) AS order_success_pct
FROM payments GROUP BY bank ORDER BY success_rate_pct, bank;
