## Approach

1. Normalise the city name in a CTE: collapse every run of whitespace into one space, then `TRIM`, `INITCAP`, and turn empty strings into NULL then 'Unknown' with `COALESCE(NULLIF(...), 'Unknown')`. Otherwise one city splits into several groups.
2. Group by the cleaned city and count zones, sum population.
3. Density is the ratio of the sums, `SUM(population) / SUM(area_km2)`, not the average of each zone's density. Protect the division with `NULLIF(..., 0)`.
4. The other columns use `SQRT`, `LENGTH(population::text)` and `COUNT(*) FILTER (...)`.

## Reference query

```sql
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
```

## Common mistakes

- Averages per-zone densities instead of dividing the two sums
- COUNT(CASE ... ELSE 0 END) → counts every zone, not only recent launches
- Only TRIM + INITCAP (no whitespace collapse) → 'Kessel  Bay' and 'Kessel Bay' become separate groups

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
