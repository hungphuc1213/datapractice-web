-- Expected verdict: WA
-- Bug: ignores the cost of failed calls
-- Bug (vi): bỏ qua chi phí của các lần gọi lỗi
SELECT r.team, COUNT(*) AS requests,
       ROUND(COUNT(*) FILTER (WHERE r.status = 'success') * 100.0 / COUNT(*), 2) AS success_rate,
       ROUND(SUM(CASE WHEN r.status = 'success' THEN r.input_tokens::numeric * p.input_price + r.output_tokens::numeric * p.output_price ELSE 0 END) / 1000000, 2) AS cost
FROM ai_requests r CROSS JOIN token_prices p GROUP BY r.team ORDER BY cost DESC, r.team;
