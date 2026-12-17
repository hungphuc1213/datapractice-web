-- Expected verdict: WA
-- Bug: keeps blank emails as an empty domain
-- Bug (vi): giữ email trống thành một domain rỗng
SELECT SPLIT_PART(LOWER(TRIM(email)), '@', 2) AS domain, COUNT(*) AS leads FROM leads
WHERE email IS NOT NULL GROUP BY 1 ORDER BY leads DESC, domain;
