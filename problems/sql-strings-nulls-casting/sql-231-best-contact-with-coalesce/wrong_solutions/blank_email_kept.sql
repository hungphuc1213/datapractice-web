-- Expected verdict: WA
-- Bug: keeps a blank email as the contact
-- Bug (vi): giữ email trống làm kênh liên hệ
SELECT lead_id, COALESCE(TRIM(email), phone, 'no contact') AS contact, COALESCE(source, 'Unknown') AS source FROM leads ORDER BY lead_id;
