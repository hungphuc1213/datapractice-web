-- Expected verdict: WA
-- Bug: WHERE only on the second SELECT -> app visits outside January leak in
SELECT customer_id, visit_date FROM traffic_app
UNION
SELECT customer_id, visit_date FROM traffic_web
WHERE visit_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31';
