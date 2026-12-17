SELECT
    campaign,
    ROUND(signups * 100.0 / NULLIF(clicks, 0), 2)  AS signup_rate,
    ROUND(spend::numeric / NULLIF(signups, 0), 0)  AS cost_per_signup
FROM campaigns
ORDER BY campaign;
