-- Expected verdict: WA
-- Bug: returns 0 instead of NULL when there is nothing to divide by
-- Bug (vi): trả về 0 thay vì NULL khi mẫu số bằng 0
SELECT campaign,
       CASE WHEN clicks = 0 THEN 0 ELSE ROUND(signups * 100.0 / clicks, 2) END AS signup_rate,
       CASE WHEN signups = 0 THEN 0 ELSE ROUND(spend::numeric / signups, 0) END AS cost_per_signup
FROM campaigns ORDER BY campaign;
