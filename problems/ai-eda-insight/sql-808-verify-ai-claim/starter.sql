-- Problem: sql-808-verify-ai-claim
-- Tables: funnel
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

WITH r AS (
    SELECT device,
           MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'before') AS b,
           MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'after') AS a
    FROM funnel
    GROUP BY device
),
t AS (
    SELECT device, b, a FROM r
    UNION ALL
    SELECT 'Total', AVG(b), AVG(a) FROM r
)
SELECT device, ROUND(b, 2) AS cr_before, ROUND(a, 2) AS cr_after, ROUND(a - b, 2) AS change_pp
FROM t
ORDER BY (device = 'Total'), device;
