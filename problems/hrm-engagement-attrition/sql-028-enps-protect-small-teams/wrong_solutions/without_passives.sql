-- Expected verdict: WA
-- Bug: divides by promoters and detractors only: scores 7 and 8 are forgotten
-- Bug (vi): chỉ chia cho promoters và detractors: quên điểm 7 và 8
SELECT t.team, t.employees, COUNT(a.answer_id) AS answers, ROUND(COUNT(a.answer_id) * 100.0 / t.employees, 1) AS response_rate_pct,
       CASE WHEN COUNT(a.answer_id) >= 5 THEN ROUND((COUNT(*) FILTER (WHERE a.score >= 9) - COUNT(*) FILTER (WHERE a.score <= 6)) * 100.0 / NULLIF(COUNT(*) FILTER (WHERE a.score >= 9 OR a.score <= 6), 0), 1) END AS enps
FROM teams t LEFT JOIN answers a ON a.team = t.team GROUP BY t.team, t.employees ORDER BY t.team;
