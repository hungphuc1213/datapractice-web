WITH flags AS (
    SELECT
        i.user_id,
        i.install_date,
        BOOL_OR(a.active_date = i.install_date + 7) AS exact7,
        BOOL_OR(a.active_date BETWEEN i.install_date + 1 AND i.install_date + 7) AS within7
    FROM installs i
    LEFT JOIN activity a ON a.user_id = i.user_id
    GROUP BY i.user_id, i.install_date
)
SELECT
    install_date,
    COUNT(*) AS installs,
    ROUND(COUNT(*) FILTER (WHERE exact7) * 100.0 / COUNT(*), 2) AS d7_exact,
    ROUND(COUNT(*) FILTER (WHERE within7) * 100.0 / COUNT(*), 2) AS d7_within
FROM flags
GROUP BY install_date
ORDER BY install_date;
