SELECT
    p.rider_id,
    p.rider_name,
    inv.rider_name       AS inviter_name,
    ginv.rider_name      AS grand_inviter_name,
    COUNT(invitee.rider_id)  AS direct_invite_count
FROM riders p
LEFT JOIN riders inv                  -- level 1: who invited p
    ON p.invited_by = inv.rider_id
LEFT JOIN riders ginv                 -- level 2: who invited p's inviter
    ON inv.invited_by = ginv.rider_id
LEFT JOIN riders invitee                  -- people p invited directly
    ON invitee.invited_by = p.rider_id
GROUP BY p.rider_id, p.rider_name, inv.rider_name, ginv.rider_name;
