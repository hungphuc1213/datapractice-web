-- Expected verdict: WA
-- Bug: LIKE is case-sensitive: misses NGUYEN and facebook ads
-- Bug (vi): LIKE phân biệt hoa thường: bỏ sót NGUYEN và facebook ads
SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source FROM leads
WHERE full_name LIKE '%Nguyen%' AND source LIKE 'Facebook%' ORDER BY lead_id;
