-- Expected verdict: WA
-- Bug: on equal length keeps the latest run instead of the earliest
-- Bug (vi): khi dài bằng nhau lại lấy chuỗi muộn nhất
WITH g AS (SELECT player_id, login_day, login_day - (ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY login_day))::int AS grp FROM logins),
     runs AS (SELECT player_id, MIN(login_day) AS run_start, COUNT(*) AS run_days FROM g GROUP BY player_id, grp),
     best AS (SELECT player_id, run_start, run_days, ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY run_days DESC, run_start DESC) AS rn,
                     SUM(run_days) OVER (PARTITION BY player_id) AS active_days FROM runs)
SELECT player_id, active_days, run_days AS longest_streak, run_start AS streak_start FROM best WHERE rn = 1 ORDER BY player_id;
