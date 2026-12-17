-- Expected verdict: WA
-- Bug: reports the number of login days, not the longest run
-- Bug (vi): báo số ngày đăng nhập chứ không phải chuỗi dài nhất
SELECT player_id, COUNT(*) AS active_days, COUNT(*) AS longest_streak, MIN(login_day) AS streak_start
FROM logins GROUP BY player_id ORDER BY player_id;
