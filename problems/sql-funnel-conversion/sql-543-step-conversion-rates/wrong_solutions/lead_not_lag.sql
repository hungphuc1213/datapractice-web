-- Expected verdict: WA
-- Bug: uses LEAD (next step) instead of LAG
-- Bug (vi): dùng LEAD (bước sau) thay vì LAG
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
), c AS (SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users FROM steps s LEFT JOIN events e ON e.event = s.step GROUP BY s.step_no, s.step)
           SELECT step_no, step, users, ROUND(users * 100.0 / NULLIF(LEAD(users) OVER (ORDER BY step_no), 0), 1) AS step_rate,
                  ROUND(users * 100.0 / NULLIF(FIRST_VALUE(users) OVER (ORDER BY step_no), 0), 1) AS overall_rate FROM c ORDER BY step_no;
