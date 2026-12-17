-- Expected verdict: WA
-- Bug: does not trim: a trailing space stays in the domain
-- Bug (vi): không TRIM: khoảng trắng cuối vẫn nằm trong domain
SELECT SPLIT_PART(LOWER(email), '@', 2) AS domain, COUNT(*) AS leads FROM leads
WHERE NULLIF(TRIM(email), '') IS NOT NULL GROUP BY 1 ORDER BY leads DESC, domain;
