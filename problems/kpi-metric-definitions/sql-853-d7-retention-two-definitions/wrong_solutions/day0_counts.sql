-- Expected verdict: WA
-- Bug: `within` starts at day 0, so everyone is retained
-- Bug (vi): `within` tính từ ngày 0 nên ai cũng được tính là quay lại
WITH f AS (SELECT i.user_id, i.install_date, BOOL_OR(a.active_date = i.install_date + 7) AS exact7,
                  BOOL_OR(a.active_date BETWEEN i.install_date AND i.install_date + 7) AS within7
           FROM installs i LEFT JOIN activity a ON a.user_id = i.user_id GROUP BY i.user_id, i.install_date)
SELECT install_date, COUNT(*) AS installs, ROUND(COUNT(*) FILTER (WHERE exact7) * 100.0 / COUNT(*), 2) AS d7_exact,
       ROUND(COUNT(*) FILTER (WHERE within7) * 100.0 / COUNT(*), 2) AS d7_within
FROM f GROUP BY install_date ORDER BY install_date;
