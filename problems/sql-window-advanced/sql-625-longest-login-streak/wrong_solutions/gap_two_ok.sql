-- Expected verdict: WA
-- Bug: lag test `<= 2 days` merges runs separated by one missing day
-- Bug (vi): điều kiện `<= 2 ngày` gộp các chuỗi cách nhau một ngày trống
WITH l AS (SELECT player_id, login_day, CASE WHEN login_day - LAG(login_day) OVER (PARTITION BY player_id ORDER BY login_day) <= 2 THEN 0 ELSE 1 END AS new_run FROM logins),
     g AS (SELECT player_id, login_day, SUM(new_run) OVER (PARTITION BY player_id ORDER BY login_day) AS grp FROM l),
     runs AS (SELECT player_id, MIN(login_day) AS run_start, COUNT(*) AS run_days FROM g GROUP BY player_id, grp),
     best AS (SELECT player_id, run_start, run_days, ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY run_days DESC, run_start) AS rn,
                     SUM(run_days) OVER (PARTITION BY player_id) AS active_days FROM runs)
SELECT player_id, active_days, run_days AS longest_streak, run_start AS streak_start FROM best WHERE rn = 1 ORDER BY player_id;
