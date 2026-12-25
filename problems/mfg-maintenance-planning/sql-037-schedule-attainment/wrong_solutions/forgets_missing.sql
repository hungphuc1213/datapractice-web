-- Expected verdict: WA
-- Bug: an inner join forgets planned models that were not made at all
-- Bug (vi): inner join bỏ quên dòng trong kế hoạch mà không làm chiếc nào
WITH a AS (SELECT week_no, model, SUM(quantity) AS qty FROM produced GROUP BY week_no, model)
SELECT p.week_no, SUM(p.quantity) AS planned, SUM(COALESCE(a.qty, 0)) AS produced_of_plan, ROUND(SUM(LEAST(COALESCE(a.qty, 0), p.quantity)) * 100.0 / SUM(p.quantity), 1) AS attainment_pct,
       COUNT(*) FILTER (WHERE COALESCE(a.qty, 0) < p.quantity) AS models_short
FROM plan p JOIN a ON a.week_no = p.week_no AND a.model = p.model GROUP BY p.week_no ORDER BY p.week_no;
