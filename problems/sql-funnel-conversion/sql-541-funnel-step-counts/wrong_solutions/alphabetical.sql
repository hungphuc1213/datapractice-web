-- Expected verdict: WA
-- Bug: sorts the steps alphabetically
-- Bug (vi): sắp các bước theo bảng chữ cái
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
)
           SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users FROM steps s LEFT JOIN events e ON e.event = s.step
           GROUP BY s.step_no, s.step ORDER BY s.step;
