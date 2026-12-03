-- Expected verdict: WA
-- Bug: Average computed from rides without joining stations -> unknown stations skew the average
-- Bug (vi): Tính trung bình trên các chuyến mà không join stations → trạm không xác định làm lệch trung bình
WITH station_revenue AS (
    SELECT m.station_id, m.station_name, SUM(t.fare) AS revenue
    FROM rides t INNER JOIN stations m ON t.station_id = m.station_id
    WHERE t.ride_status = 'completed'
    GROUP BY m.station_id, m.station_name
)
SELECT station_id, station_name, revenue FROM station_revenue
WHERE revenue > (
    SELECT AVG(rev) FROM (
        SELECT station_id, SUM(fare) AS rev FROM rides WHERE ride_status = 'completed' GROUP BY station_id
    ) x
);
