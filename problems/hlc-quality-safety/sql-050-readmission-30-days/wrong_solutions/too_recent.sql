-- Expected verdict: WA
-- Bug: includes June discharges, whose 30 days are not over
-- Bug (vi): tính cả ca xuất viện trong tháng 6, khi chưa đủ 30 ngày
WITH idx AS (SELECT * FROM stays WHERE discharged_on BETWEEN DATE '2026-01-01' AND DATE '2026-06-30' AND died = 'no'),
r AS (
    SELECT i.stay_id, i.department, EXISTS (
        SELECT 1 FROM stays s WHERE s.patient_id = i.patient_id AND s.planned = 'no' AND s.admitted_on > i.discharged_on AND s.admitted_on <= i.discharged_on + 30
    ) AS back
    FROM idx i
)
SELECT department, COUNT(*) AS discharges, COUNT(*) FILTER (WHERE back) AS readmitted, ROUND(COUNT(*) FILTER (WHERE back) * 100.0 / COUNT(*), 1) AS readmission_pct
FROM r GROUP BY department ORDER BY department;
