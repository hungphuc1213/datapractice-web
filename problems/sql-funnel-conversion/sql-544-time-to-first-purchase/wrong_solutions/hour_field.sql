-- Expected verdict: WA
-- Bug: EXTRACT(HOUR FROM interval) drops the days of the interval
-- Bug (vi): EXTRACT(HOUR FROM interval) bỏ mất phần ngày của khoảng thời gian
WITH f AS (SELECT user_id, MIN(event_time) FILTER (WHERE event = 'visit') AS first_visit, MIN(event_time) FILTER (WHERE event = 'purchase') AS first_purchase
           FROM events GROUP BY user_id)
SELECT u.channel, COUNT(*) AS buyers, ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY EXTRACT(HOUR FROM f.first_purchase - f.first_visit)))::numeric, 1) AS median_hours
FROM f JOIN users u ON u.user_id = f.user_id WHERE f.first_purchase IS NOT NULL GROUP BY u.channel ORDER BY u.channel;
