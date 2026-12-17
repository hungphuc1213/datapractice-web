-- Expected verdict: WA
-- Bug: no PARTITION BY: the window mixes kitchens
-- Bug (vi): thiếu PARTITION BY: cửa sổ trộn các bếp
SELECT kitchen, day, boxes, SUM(boxes) OVER (ORDER BY day RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW) AS boxes_7d
FROM daily_boxes ORDER BY kitchen, day;
