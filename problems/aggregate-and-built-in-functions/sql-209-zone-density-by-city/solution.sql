WITH normalised AS (
    SELECT
        COALESCE(
            INITCAP(NULLIF(TRIM(REGEXP_REPLACE(city, '\s+', ' ', 'g')), '')),
            'Unknown'
        )            AS city,
        area_km2,
        population,
        launch_year
    FROM city_zones
)
SELECT
    city,
    COUNT(*)                                                         AS zone_count,
    SUM(population)                                                  AS total_population,
    ROUND(SUM(population)::numeric / NULLIF(SUM(area_km2), 0), 2)    AS density_per_km2,
    ROUND(AVG(SQRT(area_km2))::numeric, 2)                           AS avg_side_km,
    MAX(LENGTH(population::text))                                    AS max_pop_digits,
    COUNT(*) FILTER (WHERE launch_year >= 2025)                      AS launched_2025_plus
FROM normalised
GROUP BY city
ORDER BY zone_count DESC, city;
