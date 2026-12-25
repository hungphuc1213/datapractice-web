-- Expected verdict: WA
-- Bug: picks the most frequent reason: many stops of three minutes beat one long breakdown
-- Bug (vi): chọn nguyên nhân xảy ra nhiều nhất: nhiều lần dừng ba phút thắng một lần hỏng dài
WITH r AS (SELECT line, reason, COUNT(*) AS stops, SUM(minutes) AS minutes FROM stops WHERE reason <> 'Planned maintenance' GROUP BY line, reason),
k AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY line ORDER BY stops DESC, reason) AS rn, SUM(minutes) OVER (PARTITION BY line) AS total FROM r)
SELECT line, reason AS top_reason, stops, minutes, ROUND(minutes * 100.0 / total, 1) AS share_pct FROM k WHERE rn = 1 ORDER BY line;
