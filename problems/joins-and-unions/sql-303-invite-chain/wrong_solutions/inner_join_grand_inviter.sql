-- Expected verdict: WA
-- Bug: INNER JOIN for the inviter's inviter -> riders whose inviter has no (existing) inviter disappear
-- Bug (vi): INNER JOIN cho người mời của người mời → khách có người mời không có người mời (còn tồn tại) bị biến mất
SELECT u.rider_id, u.rider_name, r.rider_name AS inviter_name, rr.rider_name AS grand_inviter_name,
       COUNT(d.rider_id) AS direct_invite_count
FROM riders u
LEFT JOIN riders r ON u.invited_by = r.rider_id
INNER JOIN riders rr ON r.invited_by = rr.rider_id
LEFT JOIN riders d ON d.invited_by = u.rider_id
GROUP BY u.rider_id, u.rider_name, r.rider_name, rr.rider_name;
