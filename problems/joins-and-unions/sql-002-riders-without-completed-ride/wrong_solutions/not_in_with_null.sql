-- Expected verdict: WA
-- Bug: NOT IN with a subquery that returns NULL -> 0 rows as soon as one rider_id is NULL
-- Bug (vi): NOT IN với subquery trả về NULL → 0 dòng ngay khi có một rider_id là NULL
SELECT rider_id, rider_name
FROM riders
WHERE rider_id NOT IN (SELECT rider_id FROM rides WHERE ride_status = 'completed');
