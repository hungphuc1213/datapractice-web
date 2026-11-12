-- Expected verdict: WA
-- Bug: UNION ALL -> duplicate rows remain
SELECT customer_id, visit_date FROM traffic_app
WHERE visit_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'
UNION ALL
SELECT customer_id, visit_date FROM traffic_web
WHERE visit_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31';
