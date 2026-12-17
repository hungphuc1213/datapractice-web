-- Expected verdict: WA
-- Bug: flags the step with the most dropped users, not the highest rate
-- Bug (vi): đánh dấu bước có nhiều người rơi nhất chứ không phải tỉ lệ cao nhất
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
), ue AS (SELECT DISTINCT user_id, event FROM events),
           c AS (SELECT s.step_no, s.step, COUNT(cur.user_id) AS users, COUNT(nxt.user_id) AS reached_next FROM steps s
                 JOIN steps n ON n.step_no = s.step_no + 1 LEFT JOIN ue cur ON cur.event = s.step
                 LEFT JOIN ue nxt ON nxt.event = n.step AND nxt.user_id = cur.user_id GROUP BY s.step_no, s.step),
           r AS (SELECT *, users - reached_next AS dropped, (users - reached_next) * 100.0 / NULLIF(users, 0) AS dr FROM c)
           SELECT step_no, step, users, reached_next, dropped, ROUND(dr, 1) AS drop_rate,
                  CASE WHEN dropped = MAX(dropped) OVER () THEN 'yes' ELSE 'no' END AS biggest_drop
           FROM r ORDER BY step_no;
