-- Expected verdict: WA
-- Bug: does not lowercase: Gmail.com and gmail.com stay apart
-- Bug (vi): không đổi chữ thường: Gmail.com và gmail.com bị tách riêng
SELECT SPLIT_PART(TRIM(email), '@', 2) AS domain, COUNT(*) AS leads FROM leads
WHERE NULLIF(TRIM(email), '') IS NOT NULL GROUP BY 1 ORDER BY leads DESC, domain;
