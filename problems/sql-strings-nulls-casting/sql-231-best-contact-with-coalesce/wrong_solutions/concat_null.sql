-- Expected verdict: WA
-- Bug: joins email and phone with ||: one NULL makes the whole contact NULL
-- Bug (vi): nối email và phone bằng ||: chỉ cần một NULL là cả contact thành NULL
SELECT lead_id, email || ' / ' || phone AS contact, COALESCE(source, 'Unknown') AS source FROM leads ORDER BY lead_id;
