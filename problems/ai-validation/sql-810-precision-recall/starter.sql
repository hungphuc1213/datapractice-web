-- Problem: sql-810-precision-recall
-- Tables: golden_set
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

WITH c AS (
    SELECT l.label,
           COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label = l.label) AS tp,
           COUNT(*) FILTER (WHERE g.human_label <> l.label AND g.ai_label = l.label) AS fp,
           COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label <> l.label) AS fn
    FROM (SELECT DISTINCT ai_label AS label FROM golden_set) l
    CROSS JOIN golden_set g
    GROUP BY l.label
)
SELECT label, tp, fp, fn,
       ROUND(tp * 100.0 / NULLIF(tp + fp, 0), 2) AS precision,
       ROUND(tp * 100.0 / NULLIF(tp + fn, 0), 2) AS recall
FROM c
ORDER BY label;
