-- Expected verdict: WA
-- Bug: divides passes by all checks, rework included
-- Bug (vi): lấy số lần đạt chia cho mọi lần kiểm tra, gồm cả lần sửa
WITH s AS (
    SELECT model, step, COUNT(*) FILTER (WHERE result = 'pass') * 1.0 / COUNT(*) AS fpy
    FROM inspections GROUP BY model, step
), w AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY model ORDER BY fpy, step) AS rn FROM s)
SELECT model, ROUND(EXP(SUM(LN(fpy))) * 100, 1) AS rty_pct, MAX(step) FILTER (WHERE rn = 1) AS weakest_step, ROUND(MIN(fpy) * 100, 1) AS weakest_fpy_pct
FROM w GROUP BY model ORDER BY model;
