SELECT r.team, COUNT(*) AS requests,
       ROUND(COUNT(*) FILTER (WHERE r.status = 'success') * 100.0 / COUNT(*), 2) AS success_rate,
       ROUND(SUM(r.input_tokens::numeric * p.input_price + r.output_tokens::numeric * p.output_price) / 1000000, 2) AS cost
FROM ai_requests r
CROSS JOIN token_prices p
GROUP BY r.team
ORDER BY cost DESC, r.team;
