-- Expected verdict: WA
-- Bug: REPLACE removes every '84' in the number, not only the prefix
-- Bug (vi): REPLACE xóa mọi '84' trong số, không chỉ ở đầu
WITH c AS (SELECT lead_id, REPLACE(REGEXP_REPLACE(phone, '[^0-9]', '', 'g'), '84', '0') AS phone_clean FROM leads WHERE phone IS NOT NULL)
SELECT lead_id, phone_clean, CASE WHEN LENGTH(phone_clean) = 10 AND phone_clean LIKE '0%' THEN 'yes' ELSE 'no' END AS is_valid
FROM c ORDER BY lead_id;
