-- Expected verdict: WA
-- Bug: checks the cart against the visit instead of the view
-- Bug (vi): so thời điểm thêm giỏ với visit thay vì với lượt xem
WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')        AS t1,
           MIN(event_time) FILTER (WHERE event = 'view_product') AS t2,
           MIN(event_time) FILTER (WHERE event = 'add_to_cart')  AS t3
    FROM events
    GROUP BY user_id
)
           SELECT COUNT(t1) AS visited, COUNT(*) FILTER (WHERE t2 >= t1) AS viewed, COUNT(*) FILTER (WHERE t3 >= t1) AS carted FROM f;
