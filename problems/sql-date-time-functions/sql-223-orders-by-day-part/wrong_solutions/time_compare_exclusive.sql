-- Expected verdict: WA
-- Bug: compares times with `< '13:59'`: 13:59:59 falls into Afternoon
-- Bug (vi): so sánh giờ với `< '13:59'`: 13:59:59 rơi vào Afternoon
SELECT CASE WHEN ordered_at::time >= '06:00' AND ordered_at::time < '11:00' THEN 'Morning'
            WHEN ordered_at::time >= '11:00' AND ordered_at::time < '13:59' THEN 'Lunch'
            WHEN ordered_at::time >= '13:59' AND ordered_at::time < '18:00' THEN 'Afternoon'
            WHEN ordered_at::time >= '18:00' AND ordered_at::time < '22:00' THEN 'Evening'
            ELSE 'Late' END AS day_part, COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders WHERE status = 'completed' GROUP BY 1;
