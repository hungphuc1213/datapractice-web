SELECT
    p.rider_id,
    p.rider_name AS rider_name,
    inv.rider_name AS inviter_name
FROM riders p
LEFT JOIN riders inv
    ON p.invited_by = inv.rider_id;
