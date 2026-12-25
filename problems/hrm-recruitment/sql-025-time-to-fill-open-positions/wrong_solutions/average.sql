-- Expected verdict: WA
-- Bug: uses the average: one position of 170 days decides everything
-- Bug (vi): dùng trung bình: một vị trí 170 ngày quyết định tất cả
SELECT department, COUNT(accepted_on) AS filled, ROUND(AVG(accepted_on - opened_on), 1) AS median_days_to_fill,
       COUNT(*) - COUNT(accepted_on) AS still_open, MAX(DATE '2026-06-30' - opened_on) FILTER (WHERE accepted_on IS NULL) AS oldest_open_days
FROM positions GROUP BY department ORDER BY department;
