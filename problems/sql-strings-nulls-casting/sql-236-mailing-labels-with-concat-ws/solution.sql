SELECT
    lead_id,
    CONCAT_WS(' - ', INITCAP(TRIM(full_name)), INITCAP(TRIM(city))) AS badge,
    LENGTH(INITCAP(TRIM(full_name)))                                 AS name_length
FROM leads
ORDER BY lead_id;
