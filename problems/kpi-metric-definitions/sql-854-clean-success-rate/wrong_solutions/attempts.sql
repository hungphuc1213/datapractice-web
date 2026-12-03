-- Expected verdict: WA
-- Bug: counts attempts: every retry adds a failure
-- Bug (vi): đếm lần thử: mỗi lần thử lại cộng thêm một lần thất bại
SELECT merchant, COUNT(*) AS requests, COUNT(*) FILTER (WHERE status = 'success') AS successful,
       ROUND(COUNT(*) FILTER (WHERE status = 'success') * 100.0 / COUNT(*), 2) AS success_rate
FROM payment_attempts WHERE NOT is_test GROUP BY merchant ORDER BY merchant;
