-- Expected verdict: WA
-- Bug: measures the raw name with its spaces
-- Bug (vi): đo độ dài tên gốc còn khoảng trắng
SELECT lead_id, CONCAT_WS(' - ', INITCAP(TRIM(full_name)), INITCAP(TRIM(city))) AS badge,
       LENGTH(full_name) AS name_length FROM leads ORDER BY lead_id;
