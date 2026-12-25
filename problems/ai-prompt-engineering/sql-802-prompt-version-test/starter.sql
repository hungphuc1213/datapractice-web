-- Problem: sql-802-prompt-version-test
-- Tables: prompt_runs
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

SELECT prompt_version, COUNT(DISTINCT case_id) AS cases, COUNT(*) FILTER (WHERE is_correct) AS correct,
       ROUND(COUNT(*) FILTER (WHERE is_correct) * 100.0 / COUNT(*), 2) AS accuracy,
       ROUND(AVG(total_tokens), 2) AS avg_tokens
FROM prompt_runs
GROUP BY prompt_version
ORDER BY accuracy DESC, prompt_version;
