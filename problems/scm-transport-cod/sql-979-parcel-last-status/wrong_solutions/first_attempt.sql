-- Expected verdict: WA
-- Bug: keeps the first attempt instead of the last one
-- Bug (vi): giữ lần giao đầu thay cho lần cuối
WITH l AS (SELECT DISTINCT ON (parcel_id) parcel_id, hub, attempt_no, outcome FROM attempts ORDER BY parcel_id, attempt_no )
SELECT hub, COUNT(*) AS parcels, COUNT(*) FILTER (WHERE outcome = 'delivered') AS delivered,
       COUNT(*) FILTER (WHERE outcome = 'failed' AND attempt_no = 3) AS to_return, COUNT(*) FILTER (WHERE outcome = 'failed' AND NOT attempt_no = 3) AS to_retry,
       ROUND(AVG(attempt_no), 2) AS attempts_per_parcel
FROM l GROUP BY hub ORDER BY hub;
