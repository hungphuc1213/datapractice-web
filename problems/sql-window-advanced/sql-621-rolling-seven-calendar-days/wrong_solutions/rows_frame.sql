-- Expected verdict: WA
-- Bug: ROWS 6 PRECEDING takes the last 7 rows, which can span more than 7 days
-- Bug (vi): ROWS 6 PRECEDING lấy 7 dòng gần nhất, có thể trải hơn 7 ngày
SELECT kitchen, day, boxes, SUM(boxes) OVER (PARTITION BY kitchen ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS boxes_7d
FROM daily_boxes ORDER BY kitchen, day;
