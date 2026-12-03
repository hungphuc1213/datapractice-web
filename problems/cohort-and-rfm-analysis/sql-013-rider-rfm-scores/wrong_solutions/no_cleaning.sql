-- Expected verdict: WA
-- Bug: Does not filter ride_status -> cancelled/refunded rides leak into R, F and M
-- Bug (vi): Không lọc ride_status → chuyến bị hủy/hoàn tiền lọt vào R, F và M
WITH valid_rides AS (
    SELECT ride_id, rider_id, ride_date, fare FROM rides WHERE rider_id IS NOT NULL
),
snapshot AS (SELECT MAX(ride_date) + 1 AS snapshot_date FROM valid_rides),
rfm_raw AS (
    SELECT v.rider_id, s.snapshot_date - MAX(v.ride_date) AS recency_days,
           COUNT(DISTINCT v.ride_id) AS frequency, SUM(v.fare) AS monetary
    FROM valid_rides v CROSS JOIN snapshot s GROUP BY v.rider_id, s.snapshot_date
),
rfm_score AS (
    SELECT *, NTILE(5) OVER (ORDER BY recency_days DESC, rider_id ASC) AS r_score,
           NTILE(5) OVER (ORDER BY frequency ASC, rider_id ASC) AS f_score,
           NTILE(5) OVER (ORDER BY monetary ASC, rider_id ASC) AS m_score
    FROM rfm_raw
)
SELECT rider_id, recency_days, frequency, monetary, r_score, f_score, m_score,
       CAST(r_score AS TEXT) || CAST(f_score AS TEXT) || CAST(m_score AS TEXT) AS rfm_code
FROM rfm_score;
