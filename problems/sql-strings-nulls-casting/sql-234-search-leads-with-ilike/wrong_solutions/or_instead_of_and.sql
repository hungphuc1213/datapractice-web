-- Expected verdict: WA
-- Bug: OR between the two conditions
-- Bug (vi): dùng OR giữa hai điều kiện
SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source FROM leads
WHERE full_name ILIKE '%nguyen%' OR source ILIKE 'facebook%' ORDER BY lead_id;
