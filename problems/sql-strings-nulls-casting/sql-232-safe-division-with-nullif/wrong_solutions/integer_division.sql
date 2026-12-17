-- Expected verdict: WA
-- Bug: signups * 100 / clicks is an integer division
-- Bug (vi): signups * 100 / clicks là phép chia số nguyên
SELECT campaign, ROUND(signups * 100 / NULLIF(clicks, 0), 2) AS signup_rate,
       ROUND(spend / NULLIF(signups, 0), 0) AS cost_per_signup
FROM campaigns ORDER BY campaign;
