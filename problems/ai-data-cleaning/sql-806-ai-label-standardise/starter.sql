-- Problem: sql-806-ai-label-standardise
-- Tables: tickets, label_map
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

SELECT m.clean_label AS label, COUNT(*) AS tickets,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS share
FROM tickets t
JOIN label_map m ON m.raw_label = LOWER(TRIM(t.ai_label))
GROUP BY m.clean_label
ORDER BY tickets DESC, label;
