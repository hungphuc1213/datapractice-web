-- Expected verdict: WA
-- Bug: sorts by the day name alphabetically (Friday, Monday, …)
-- Bug (vi): sắp xếp theo tên thứ theo bảng chữ cái (Friday, Monday, …)
SELECT EXTRACT(ISODOW FROM ordered_at)::int AS iso_weekday, TO_CHAR(ordered_at, 'FMDay') AS weekday_name,
       COUNT(*) AS orders, ROUND(AVG(amount), 0) AS avg_amount
FROM orders WHERE status = 'completed' GROUP BY 1, 2 ORDER BY weekday_name;
