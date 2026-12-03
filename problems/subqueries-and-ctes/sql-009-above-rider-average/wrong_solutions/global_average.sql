-- Expected verdict: WA
-- Bug: Compares with the overall average instead of the rider's own average
-- Bug (vi): So sánh với trung bình chung thay vì trung bình của chính khách
SELECT t.ride_id, t.rider_id, t.fare,
    ROUND((SELECT AVG(fare) FROM rides WHERE ride_status = 'completed'), 2) AS rider_avg_fare
FROM rides t
WHERE t.ride_status = 'completed' AND t.rider_id IS NOT NULL
  AND t.fare > (SELECT AVG(fare) FROM rides WHERE ride_status = 'completed');
