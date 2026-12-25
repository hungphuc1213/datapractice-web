-- Expected verdict: WA
-- Bug: scores every run instead of the last run of each question
-- Bug (vi): chấm mọi lần chạy thay vì lần chạy cuối của mỗi câu
SELECT prompt_version, COUNT(DISTINCT case_id) AS cases, COUNT(*) FILTER (WHERE is_correct) AS correct,
       ROUND(COUNT(*) FILTER (WHERE is_correct) * 100.0 / COUNT(*), 2) AS accuracy,
       ROUND(AVG(total_tokens), 2) AS avg_tokens
FROM prompt_runs
GROUP BY prompt_version
ORDER BY accuracy DESC, prompt_version;
