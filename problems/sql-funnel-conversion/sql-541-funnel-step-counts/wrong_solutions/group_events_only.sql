-- Expected verdict: WA
-- Bug: groups the events table only: no step_no and no row for an unreached step
-- Bug (vi): chỉ GROUP BY bảng events: không có step_no và không có dòng cho bước chưa ai đạt
SELECT CASE event WHEN 'visit' THEN 1 WHEN 'view_product' THEN 2 WHEN 'add_to_cart' THEN 3 WHEN 'checkout' THEN 4 ELSE 5 END AS step_no,
       event AS step, COUNT(*) AS users
FROM events GROUP BY event ORDER BY step_no;
