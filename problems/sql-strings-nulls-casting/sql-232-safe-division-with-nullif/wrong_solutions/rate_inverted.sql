-- Expected verdict: WA
-- Bug: divides clicks by signups
-- Bug (vi): lấy clicks chia signups
SELECT campaign, ROUND(clicks * 100.0 / NULLIF(signups, 0), 2) AS signup_rate,
       ROUND(spend::numeric / NULLIF(signups, 0), 0) AS cost_per_signup
FROM campaigns ORDER BY campaign;
