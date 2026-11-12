-- Expected verdict: WA
-- Bug: visit_date < '2026-01-31' -> the last day of the month is lost
SELECT customer_id, visit_date FROM traffic_app
WHERE visit_date >= DATE '2026-01-01' AND visit_date < DATE '2026-01-31'
UNION
SELECT customer_id, visit_date FROM traffic_web
WHERE visit_date >= DATE '2026-01-01' AND visit_date < DATE '2026-01-31';
