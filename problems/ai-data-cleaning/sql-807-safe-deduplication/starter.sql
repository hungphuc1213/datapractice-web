-- Problem: sql-807-safe-deduplication
-- Tables: customers_raw
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

WITH r AS (
    SELECT record_id, LOWER(TRIM(email)) AS email_key, city, updated_at,
           ROW_NUMBER() OVER (PARTITION BY email ORDER BY updated_at DESC, record_id DESC) AS rn
    FROM customers_raw
)
SELECT record_id, email_key, city, updated_at
FROM r
WHERE rn = 1
ORDER BY record_id;
