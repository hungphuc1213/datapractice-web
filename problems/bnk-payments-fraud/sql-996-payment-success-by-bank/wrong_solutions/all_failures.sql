-- Expected verdict: WA
-- Bug: counts customer failures as technical
-- Bug (vi): tính lỗi của khách là lỗi hệ thống
SELECT bank, COUNT(*) AS attempts, ROUND(COUNT(*) FILTER (WHERE status = 'success') * 100.0 / COUNT(*), 2) AS success_rate_pct,
       ROUND(COUNT(*) FILTER (WHERE status = 'failed') * 100.0 / COUNT(*), 2) AS technical_fail_pct,
       ROUND(COUNT(DISTINCT order_id) FILTER (WHERE status = 'success') * 100.0 / COUNT(DISTINCT order_id), 2) AS order_success_pct
FROM payments GROUP BY bank ORDER BY success_rate_pct, bank;
