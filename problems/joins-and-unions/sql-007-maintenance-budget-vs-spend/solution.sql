SELECT
    COALESCE(b.district_name, a.district_name)                  AS district_name,
    COALESCE(b.budget, 0)                                 AS budget,
    COALESCE(a.spend, 0)                           AS spend,
    COALESCE(a.spend, 0) - COALESCE(b.budget, 0)   AS variance
FROM maintenance_budget b
FULL JOIN maintenance_spend a
    ON b.district_name = a.district_name;
