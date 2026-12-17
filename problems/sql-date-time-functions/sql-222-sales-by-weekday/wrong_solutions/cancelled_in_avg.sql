-- Expected verdict: WA
-- Bug: keeps cancelled orders
-- Bug (vi): giữ cả đơn bị hủy
SELECT EXTRACT(ISODOW FROM ordered_at)::int AS iso_weekday, TO_CHAR(ordered_at, 'FMDay') AS weekday_name,
       COUNT(*) AS orders, ROUND(AVG(amount), 0) AS avg_amount
FROM orders GROUP BY 1, 2 ORDER BY 1;
