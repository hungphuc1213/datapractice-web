-- Expected verdict: WA
-- Bug: treats planned maintenance as the biggest problem
-- Bug (vi): coi bảo trì theo kế hoạch là vấn đề lớn nhất
WITH r AS (SELECT line, reason, COUNT(*) AS stops, SUM(minutes) AS minutes FROM stops GROUP BY line, reason),
k AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY line ORDER BY minutes DESC, reason) AS rn, SUM(minutes) OVER (PARTITION BY line) AS total FROM r)
SELECT line, reason AS top_reason, stops, minutes, ROUND(minutes * 100.0 / total, 1) AS share_pct FROM k WHERE rn = 1 ORDER BY line;
