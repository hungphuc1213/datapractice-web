-- Expected verdict: WA
-- Bug: keeps test transactions
-- Bug (vi): giữ lại giao dịch test
WITH req AS (SELECT merchant, request_id, BOOL_OR(status = 'success') AS ok FROM payment_attempts GROUP BY merchant, request_id)
SELECT merchant, COUNT(*) AS requests, COUNT(*) FILTER (WHERE ok) AS successful,
       ROUND(COUNT(*) FILTER (WHERE ok) * 100.0 / COUNT(*), 2) AS success_rate
FROM req GROUP BY merchant ORDER BY merchant;
