-- Problem: sql-801-ai-pilot-cost
-- Tables: ai_requests, token_prices
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

SELECT r.team, COUNT(*) AS requests,
       ROUND(COUNT(*) FILTER (WHERE r.status = 'success') * 100.0 / COUNT(*), 2) AS success_rate,
       ROUND(SUM((r.input_tokens + r.output_tokens)::numeric * p.input_price) / 1000000, 2) AS cost
FROM ai_requests r
CROSS JOIN token_prices p
GROUP BY r.team
ORDER BY cost DESC, r.team;
