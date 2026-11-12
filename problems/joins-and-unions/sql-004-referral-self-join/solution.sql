SELECT
    u.user_id,
    u.full_name AS user_name,
    r.full_name AS referrer_name
FROM users u
LEFT JOIN users r
    ON u.referrer_id = r.user_id;
