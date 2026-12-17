WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')        AS t1,
           MIN(event_time) FILTER (WHERE event = 'view_product') AS t2,
           MIN(event_time) FILTER (WHERE event = 'add_to_cart')  AS t3
    FROM events
    GROUP BY user_id
)
        SELECT
            COUNT(t1)                                                    AS visited,
            COUNT(*) FILTER (WHERE t2 >= t1)                             AS viewed,
            COUNT(*) FILTER (WHERE t2 >= t1 AND t3 >= t2)                AS carted
        FROM f;
