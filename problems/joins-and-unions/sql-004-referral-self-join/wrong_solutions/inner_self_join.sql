-- Expected verdict: WA
-- Bug: INNER JOIN -> users without a referrer disappear
SELECT u.user_id, u.full_name AS user_name, r.full_name AS referrer_name
FROM users u
INNER JOIN users r ON u.referrer_id = r.user_id;
