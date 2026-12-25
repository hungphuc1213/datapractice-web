-- Expected verdict: WA
-- Bug: joins the batches without adding them up, so the plan is repeated
-- Bug (vi): join thẳng các lô mà không cộng trước nên kế hoạch bị lặp
WITH a AS (SELECT week_no, model, quantity AS qty FROM produced)
SELECT p.week_no, SUM(p.quantity) AS planned, SUM(COALESCE(a.qty, 0)) AS produced_of_plan, ROUND(SUM(LEAST(COALESCE(a.qty, 0), p.quantity)) * 100.0 / SUM(p.quantity), 1) AS attainment_pct,
       COUNT(*) FILTER (WHERE COALESCE(a.qty, 0) < p.quantity) AS models_short
FROM plan p LEFT JOIN a ON a.week_no = p.week_no AND a.model = p.model GROUP BY p.week_no ORDER BY p.week_no;
