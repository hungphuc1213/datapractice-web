-- Expected verdict: WA
-- Bug: ILIKE for the name but plain LIKE for the source: misses 'facebook ads'
-- Bug (vi): dùng ILIKE cho tên nhưng LIKE cho source: bỏ sót 'facebook ads'
SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source FROM leads
WHERE full_name ILIKE '%nguyen%' AND source LIKE 'Facebook%' ORDER BY lead_id;
