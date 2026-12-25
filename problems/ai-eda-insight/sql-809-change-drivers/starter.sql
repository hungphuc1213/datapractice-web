-- Problem: sql-809-change-drivers
-- Tables: category_revenue
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

WITH q AS (
    SELECT MIN(quarter) AS q0, MAX(quarter) AS q1 FROM category_revenue
)
SELECT a.category, a.revenue AS revenue_before, b.revenue AS revenue_after, b.revenue - a.revenue AS change,
       ROUND((b.revenue - a.revenue) * 100.0 / SUM(a.revenue) OVER (), 2) AS contribution_pp
FROM category_revenue a
CROSS JOIN q
JOIN category_revenue b ON b.category = a.category AND b.quarter = q.q1
WHERE a.quarter = q.q0
ORDER BY change, a.category;
