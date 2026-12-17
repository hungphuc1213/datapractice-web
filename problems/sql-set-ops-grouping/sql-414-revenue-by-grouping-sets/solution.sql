SELECT
    CASE WHEN GROUPING(channel) = 0 THEN 'channel'
         WHEN GROUPING(region) = 0  THEN 'region'
         ELSE 'total' END                     AS breakdown,
    COALESCE(channel, region, 'All')          AS value,
    SUM(amount)                               AS revenue,
    COUNT(*)                                  AS sales
FROM sales
WHERE NOT returned
GROUP BY GROUPING SETS ((channel), (region), ())
ORDER BY 1, 2;
