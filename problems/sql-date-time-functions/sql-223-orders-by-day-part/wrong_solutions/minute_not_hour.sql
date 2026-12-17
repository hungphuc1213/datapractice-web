-- Expected verdict: WA
-- Bug: extracts MINUTE instead of HOUR
-- Bug (vi): lấy MINUTE thay vì HOUR
SELECT CASE WHEN EXTRACT(MINUTE FROM ordered_at) BETWEEN 6 AND 10 THEN 'Morning'
            WHEN EXTRACT(MINUTE FROM ordered_at) BETWEEN 11 AND 13 THEN 'Lunch'
            WHEN EXTRACT(MINUTE FROM ordered_at) BETWEEN 14 AND 17 THEN 'Afternoon'
            WHEN EXTRACT(MINUTE FROM ordered_at) BETWEEN 18 AND 21 THEN 'Evening'
            ELSE 'Late' END AS day_part, COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders WHERE status = 'completed' GROUP BY 1;
