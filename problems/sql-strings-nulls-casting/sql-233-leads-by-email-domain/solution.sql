SELECT
    SPLIT_PART(LOWER(TRIM(email)), '@', 2) AS domain,
    COUNT(*)                               AS leads
FROM leads
WHERE NULLIF(TRIM(email), '') IS NOT NULL
GROUP BY 1
ORDER BY leads DESC, domain;
