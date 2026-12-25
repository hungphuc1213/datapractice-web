-- Expected verdict: WA
-- Bug: removes the customers without an e-mail
-- Bug (vi): xóa mất khách không có e-mail
WITH k AS (SELECT record_id, LOWER(TRIM(email)) AS email_key, city, updated_at FROM customers_raw),
     r AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY email_key ORDER BY updated_at DESC, record_id DESC) AS rn FROM k)
SELECT record_id, email_key, city, updated_at FROM r WHERE rn = 1 AND email_key IS NOT NULL ORDER BY record_id;
