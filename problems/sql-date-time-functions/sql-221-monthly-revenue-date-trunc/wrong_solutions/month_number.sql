-- Expected verdict: WA
-- Bug: groups by EXTRACT(MONTH): the output is a month number, and the same month of two years would merge
-- Bug (vi): gom theo EXTRACT(MONTH): kết quả chỉ là số tháng, và cùng tháng của hai năm sẽ bị gộp
SELECT EXTRACT(MONTH FROM ordered_at)::int AS month_start, COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders WHERE status = 'completed' GROUP BY 1 ORDER BY 1;
