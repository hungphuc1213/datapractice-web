-- Expected verdict: WA
-- Bug: Compares station revenue with the average of a single ride (wrong aggregation level)
-- Bug (vi): So sánh doanh thu trạm với trung bình của từng chuyến (sai cấp tổng hợp)
WITH station_revenue AS (
    SELECT m.station_id, m.station_name, SUM(t.fare) AS revenue
    FROM rides t INNER JOIN stations m ON t.station_id = m.station_id
    WHERE t.ride_status = 'completed'
    GROUP BY m.station_id, m.station_name
)
SELECT station_id, station_name, revenue FROM station_revenue
WHERE revenue > (SELECT AVG(fare) FROM rides WHERE ride_status = 'completed');
