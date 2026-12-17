-- Expected verdict: WA
-- Bug: tries the phone before the email
-- Bug (vi): ưu tiên số điện thoại trước email
SELECT lead_id, COALESCE(phone, NULLIF(TRIM(email), ''), 'no contact') AS contact, COALESCE(source, 'Unknown') AS source FROM leads ORDER BY lead_id;
