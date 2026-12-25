-- Expected verdict: WA
-- Bug: divides bad loans by all applications, rejected ones included
-- Bug (vi): chia nợ xấu cho mọi hồ sơ, kể cả hồ sơ bị từ chối
SELECT CASE WHEN a.score >= 700 THEN 'A 700+' WHEN a.score >= 650 THEN 'B 650-699' WHEN a.score >= 600 THEN 'C 600-649' WHEN a.score >= 550 THEN 'D 550-599' ELSE 'E below 550' END AS score_band,
       COUNT(*) AS applications, ROUND(COUNT(*) FILTER (WHERE a.decision = 'approved') * 100.0 / COUNT(*), 2) AS approval_rate_pct,
       COUNT(p.app_id) FILTER (WHERE p.months_on_book >= 12) AS mature_loans, ROUND(COUNT(*) FILTER (WHERE p.max_dpd >= 90 AND p.months_on_book >= 12) * 100.0 / NULLIF(COUNT(*), 0), 2) AS bad_rate_pct
FROM applications a LEFT JOIN loan_performance p ON p.app_id = a.app_id GROUP BY 1 ORDER BY 1;
