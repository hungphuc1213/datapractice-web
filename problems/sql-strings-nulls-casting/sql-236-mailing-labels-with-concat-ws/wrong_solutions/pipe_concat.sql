-- Expected verdict: WA
-- Bug: || with a NULL city makes the whole badge NULL
-- Bug (vi): || với city NULL làm cả badge thành NULL
SELECT lead_id, INITCAP(TRIM(full_name)) || ' - ' || INITCAP(TRIM(city)) AS badge,
       LENGTH(INITCAP(TRIM(full_name))) AS name_length FROM leads ORDER BY lead_id;
