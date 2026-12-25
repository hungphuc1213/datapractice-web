-- Expected verdict: WA
-- Bug: charges output tokens at the input price
-- Bug (vi): tính output token theo giá của input token
SELECT r.team, COUNT(*) AS requests,
       ROUND(COUNT(*) FILTER (WHERE r.status = 'success') * 100.0 / COUNT(*), 2) AS success_rate,
       ROUND(SUM((r.input_tokens + r.output_tokens)::numeric * p.input_price) / 1000000, 2) AS cost
FROM ai_requests r
CROSS JOIN token_prices p
GROUP BY r.team
ORDER BY cost DESC, r.team;
