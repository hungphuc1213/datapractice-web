-- Expected verdict: WA
-- Bug: counts every user with the event, ignoring the order
-- Bug (vi): đếm mọi người có sự kiện, bỏ qua thứ tự
WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')        AS t1,
           MIN(event_time) FILTER (WHERE event = 'view_product') AS t2,
           MIN(event_time) FILTER (WHERE event = 'add_to_cart')  AS t3
    FROM events
    GROUP BY user_id
)
           SELECT COUNT(t1) AS visited, COUNT(t2) AS viewed, COUNT(t3) AS carted FROM f;
