SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source
FROM leads
WHERE full_name ILIKE '%nguyen%'
  AND source ILIKE 'facebook%'
ORDER BY lead_id;
