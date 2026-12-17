-- Expected verdict: WA
-- Bug: Lunch is 11-14, so 14:00:00 is counted as Lunch
-- Bug (vi): Lunch là 11-14 nên 14:00:00 bị tính vào Lunch
SELECT CASE WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 6 AND 10 THEN 'Morning'
            WHEN ordered_at::time BETWEEN '11:00' AND '14:00' THEN 'Lunch'
            WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 14 AND 17 THEN 'Afternoon'
            WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 18 AND 21 THEN 'Evening'
            ELSE 'Late' END AS day_part, COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders WHERE status = 'completed' GROUP BY 1;
