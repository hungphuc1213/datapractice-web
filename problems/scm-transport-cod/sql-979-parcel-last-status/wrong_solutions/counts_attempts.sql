-- Expected verdict: WA
-- Bug: counts failed attempts, not parcels
-- Bug (vi): đếm số lần thất bại thay vì số kiện
SELECT hub, COUNT(DISTINCT parcel_id) AS parcels, COUNT(*) FILTER (WHERE outcome = 'delivered') AS delivered, COUNT(*) FILTER (WHERE outcome = 'failed' AND attempt_no = 3) AS to_return,
       COUNT(*) FILTER (WHERE outcome = 'failed' AND attempt_no < 3) AS to_retry, ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT parcel_id), 2) AS attempts_per_parcel
FROM attempts GROUP BY hub ORDER BY hub;
