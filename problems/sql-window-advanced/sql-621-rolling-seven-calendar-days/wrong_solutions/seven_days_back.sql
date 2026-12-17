-- Expected verdict: WA
-- Bug: INTERVAL '7 days' PRECEDING makes an 8-day window
-- Bug (vi): INTERVAL '7 days' PRECEDING tạo cửa sổ 8 ngày
SELECT kitchen, day, boxes, SUM(boxes) OVER (PARTITION BY kitchen ORDER BY day RANGE BETWEEN INTERVAL '7 days' PRECEDING AND CURRENT ROW) AS boxes_7d
FROM daily_boxes ORDER BY kitchen, day;
