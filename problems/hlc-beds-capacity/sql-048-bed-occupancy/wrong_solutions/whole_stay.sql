-- Expected verdict: WA
-- Bug: adds nights of May to June
-- Bug (vi): cộng cả những đêm của tháng 5 vào tháng 6
WITH d AS (
    SELECT ward, LEAST(COALESCE(discharged_on, DATE '2026-07-01'), DATE '2026-07-01') - admitted_on AS days
    FROM stays WHERE admitted_on < DATE '2026-07-01' AND (discharged_on IS NULL OR discharged_on > DATE '2026-06-01')
)
SELECT w.ward, w.beds, SUM(d.days) AS patient_days, ROUND(SUM(d.days) / 30.0, 1) AS avg_census, ROUND(SUM(d.days) * 100.0 / (w.beds * 30), 1) AS occupancy_pct
FROM wards w JOIN d ON d.ward = w.ward GROUP BY w.ward, w.beds ORDER BY occupancy_pct DESC, w.ward;
