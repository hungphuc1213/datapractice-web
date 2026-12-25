-- Expected verdict: WA
-- Bug: averages the two device rates for the Total row
-- Bug (vi): lấy trung bình hai tỷ lệ theo thiết bị để làm dòng Total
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
