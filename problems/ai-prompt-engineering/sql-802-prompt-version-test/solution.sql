WITH ranked AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY prompt_version, case_id ORDER BY run_no DESC) AS rn
    FROM prompt_runs
)
SELECT prompt_version, COUNT(*) AS cases, COUNT(*) FILTER (WHERE is_correct) AS correct,
       ROUND(COUNT(*) FILTER (WHERE is_correct) * 100.0 / COUNT(*), 2) AS accuracy,
       ROUND(AVG(total_tokens), 2) AS avg_tokens
FROM ranked
WHERE rn = 1
GROUP BY prompt_version
ORDER BY accuracy DESC, prompt_version;
