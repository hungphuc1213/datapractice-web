SELECT t.team, t.employees, COUNT(a.answer_id) AS answers, ROUND(COUNT(a.answer_id) * 100.0 / t.employees, 1) AS response_rate_pct,
       CASE WHEN COUNT(a.answer_id) >= 5 THEN ROUND((COUNT(*) FILTER (WHERE a.score >= 9) - COUNT(*) FILTER (WHERE a.score <= 6)) * 100.0 / COUNT(a.answer_id), 1) END AS enps
FROM teams t LEFT JOIN answers a ON a.team = t.team GROUP BY t.team, t.employees ORDER BY t.team;
