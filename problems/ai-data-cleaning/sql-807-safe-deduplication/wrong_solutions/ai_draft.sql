-- Expected verdict: WA
-- Bug: partitions by the raw e-mail and merges all records without an e-mail
-- Bug (vi): chia nhóm theo e-mail thô và gộp mọi bản ghi không có e-mail thành một
WITH r AS (
    SELECT record_id, LOWER(TRIM(email)) AS email_key, city, updated_at,
           ROW_NUMBER() OVER (PARTITION BY email ORDER BY updated_at DESC, record_id DESC) AS rn
    FROM customers_raw
)
SELECT record_id, email_key, city, updated_at
FROM r
WHERE rn = 1
ORDER BY record_id;
