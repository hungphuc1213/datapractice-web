-- Expected verdict: WA
-- Bug: counts any purchase, whenever it happened
-- Bug (vi): tính mọi lần mua, bất kể lúc nào
WITH conv AS (SELECT DISTINCT user_id FROM events WHERE event = 'purchase')
SELECT DATE_TRUNC('week', u.signup_date)::date AS signup_week, COUNT(*) AS signups, COUNT(c.user_id) AS converted,
       ROUND(COUNT(c.user_id) * 100.0 / COUNT(*), 1) AS conversion_7d
FROM users u LEFT JOIN conv c ON c.user_id = u.user_id GROUP BY 1 ORDER BY 1;
