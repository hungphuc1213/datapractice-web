SELECT
    lead_id,
    COALESCE(NULLIF(TRIM(email), ''), phone, 'no contact') AS contact,
    COALESCE(source, 'Unknown')                       AS source
FROM leads
ORDER BY lead_id;
