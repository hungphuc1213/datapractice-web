WITH k AS (
    SELECT record_id, LOWER(TRIM(email)) AS email_key, city, updated_at
    FROM customers_raw
),
r AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY email_key ORDER BY updated_at DESC, record_id DESC) AS rn
    FROM k
)
SELECT record_id, email_key, city, updated_at
FROM r
WHERE rn = 1 OR email_key IS NULL
ORDER BY record_id;
