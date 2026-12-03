SELECT
    city,
    service_tier,
    COUNT(*)                                      AS trips_requested,
    COUNT(*) FILTER (WHERE status = 'completed')  AS trips_completed,
    COALESCE(SUM(fare), 0)                        AS total_fare,
    COALESCE(SUM(tip), 0)                         AS total_tips
FROM trips
GROUP BY city, service_tier;
