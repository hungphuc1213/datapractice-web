-- Expected verdict: WA
-- Bug: Reversed join condition (u.user_id = r.referrer_id) -> returns the people a user referred, not their referrer
SELECT u.user_id, u.full_name AS user_name, r.full_name AS referrer_name
FROM users u
LEFT JOIN users r ON u.user_id = r.referrer_id;
