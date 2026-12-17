WITH p AS (
    SELECT lead_id, REGEXP_REPLACE(phone, '[^0-9]', '', 'g') AS digits
    FROM leads
    WHERE phone IS NOT NULL
), c AS (
    SELECT lead_id,
           CASE WHEN digits LIKE '84%' THEN '0' || SUBSTRING(digits FROM 3) ELSE digits END AS phone_clean
    FROM p
)
SELECT lead_id, phone_clean,
       CASE WHEN LENGTH(phone_clean) = 10 AND phone_clean LIKE '0%' THEN 'yes' ELSE 'no' END AS is_valid
FROM c
ORDER BY lead_id;
