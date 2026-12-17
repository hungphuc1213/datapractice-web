-- Expected verdict: WA
-- Bug: keeps the 84 country code
-- Bug (vi): giữ nguyên mã quốc gia 84
SELECT lead_id, REGEXP_REPLACE(phone, '[^0-9]', '', 'g') AS phone_clean,
       CASE WHEN LENGTH(REGEXP_REPLACE(phone, '[^0-9]', '', 'g')) = 10 THEN 'yes' ELSE 'no' END AS is_valid
FROM leads WHERE phone IS NOT NULL ORDER BY lead_id;
