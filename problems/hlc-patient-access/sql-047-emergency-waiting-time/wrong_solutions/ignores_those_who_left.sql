-- Expected verdict: WA
-- Bug: leaves out patients who gave up: the worst cases improve the figure
-- Bug (vi): bỏ qua người đã bỏ về: những ca tệ nhất lại làm con số đẹp lên
WITH w AS (SELECT v.level, t.target_min, EXTRACT(EPOCH FROM v.seen_at - v.arrived_at) / 60 AS wait_min FROM visits v JOIN targets t ON t.level = v.level)
SELECT level, COUNT(*) AS arrivals, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY wait_min)::numeric, 1) AS median_wait,
       ROUND(PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY wait_min)::numeric, 1) AS p90_wait, ROUND(COUNT(*) FILTER (WHERE wait_min <= target_min) * 100.0 / COUNT(wait_min), 1) AS within_target_pct,
       COUNT(*) FILTER (WHERE wait_min IS NULL) AS left_without_being_seen
FROM w GROUP BY level ORDER BY level;
