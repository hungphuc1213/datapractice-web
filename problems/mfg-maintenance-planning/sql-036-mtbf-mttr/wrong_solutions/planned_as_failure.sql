-- Expected verdict: WA
-- Bug: counts planned maintenance: the best-kept machine looks unreliable
-- Bug (vi): tính cả bảo trì kế hoạch: máy được chăm kỹ trông kém tin cậy
SELECT m.machine, COUNT(j.job_id) AS failures, ROUND(m.run_hours * 1.0 / NULLIF(COUNT(j.job_id), 0), 1) AS mtbf_hours, ROUND(AVG(j.minutes) / 60.0, 2) AS mttr_hours,
       ROUND(m.run_hours * 100.0 / (m.run_hours + COALESCE(SUM(j.minutes), 0) / 60.0), 1) AS availability_pct
FROM machines m LEFT JOIN maintenance j ON j.machine = m.machine GROUP BY m.machine, m.run_hours ORDER BY m.machine;
