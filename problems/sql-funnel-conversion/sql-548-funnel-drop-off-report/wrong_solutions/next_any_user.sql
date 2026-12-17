-- Expected verdict: WA
-- Bug: reached_next counts every user of the next step, not only users of this step
-- Bug (vi): reached_next đếm mọi người của bước kế, không chỉ người của bước này
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
), ue AS (SELECT DISTINCT user_id, event FROM events),
           cnt AS (SELECT s.step_no, s.step, COUNT(ue.user_id) AS users FROM steps s LEFT JOIN ue ON ue.event = s.step GROUP BY s.step_no, s.step),
           c AS (SELECT a.step_no, a.step, a.users, b.users AS reached_next FROM cnt a JOIN cnt b ON b.step_no = a.step_no + 1),
           r AS (SELECT *, users - reached_next AS dropped, (users - reached_next) * 100.0 / NULLIF(users, 0) AS dr FROM c)
           SELECT step_no, step, users, reached_next, dropped, ROUND(dr, 1) AS drop_rate, CASE WHEN dr = MAX(dr) OVER () THEN 'yes' ELSE 'no' END AS biggest_drop
           FROM r ORDER BY step_no;
