-- Expected verdict: WA
-- Bug: Second self join uses u.invited_by instead of r.invited_by -> grand_inviter_name repeats the inviter
-- Bug (vi): Self join lần hai dùng u.invited_by thay vì r.invited_by → grand_inviter_name lặp lại người mời
SELECT u.rider_id, u.rider_name, r.rider_name AS inviter_name, rr.rider_name AS grand_inviter_name,
       COUNT(d.rider_id) AS direct_invite_count
FROM riders u
LEFT JOIN riders r ON u.invited_by = r.rider_id
LEFT JOIN riders rr ON u.invited_by = rr.rider_id
LEFT JOIN riders d ON d.invited_by = u.rider_id
GROUP BY u.rider_id, u.rider_name, r.rider_name, rr.rider_name;
