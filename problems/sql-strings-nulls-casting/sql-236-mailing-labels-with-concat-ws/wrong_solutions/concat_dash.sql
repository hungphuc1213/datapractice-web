-- Expected verdict: WA
-- Bug: CONCAT keeps ' - ' even when the city is NULL
-- Bug (vi): CONCAT vẫn giữ ' - ' khi city là NULL
SELECT lead_id, CONCAT(INITCAP(TRIM(full_name)), ' - ', INITCAP(TRIM(city))) AS badge,
       LENGTH(INITCAP(TRIM(full_name))) AS name_length FROM leads ORDER BY lead_id;
