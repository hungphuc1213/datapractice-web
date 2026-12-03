-- Expected verdict: WA
-- Bug: Treats every non-install event as activity -> a reinstall / uninstall on day 1 or day 7 counts as retained
-- Bug (vi): Coi mọi sự kiện không phải install là hoạt động → reinstall / uninstall vào ngày 1 hoặc ngày 7 bị tính là giữ chân
WITH events AS (
    SELECT
        learner_id,
        event_type,
        event_date
    FROM lesson_events
    WHERE learner_id IS NOT NULL
),

installs AS (
    SELECT
        learner_id,
        MIN(event_date) AS install_date   -- first install = cohort
    FROM events
    WHERE event_type = 'install'
    GROUP BY learner_id
),

active_days AS (
    SELECT DISTINCT
        learner_id,
        event_date
    FROM events
    WHERE event_type <> 'install'
),

retention AS (
    SELECT
        i.learner_id,
        i.install_date,
        MAX(CASE WHEN a.event_date = i.install_date + 1 THEN 1 ELSE 0 END) AS is_d1,
        MAX(CASE WHEN a.event_date = i.install_date + 7 THEN 1 ELSE 0 END) AS is_d7
    FROM installs i
    LEFT JOIN active_days a
        ON a.learner_id = i.learner_id
    GROUP BY i.learner_id, i.install_date
)

SELECT
    install_date,
    COUNT(*)                                AS cohort_size,
    SUM(is_d1)                              AS d1_learners,
    SUM(is_d7)                              AS d7_learners,
    ROUND(SUM(is_d1) * 100.0 / COUNT(*), 2) AS d1_retention_pct,
    ROUND(SUM(is_d7) * 100.0 / COUNT(*), 2) AS d7_retention_pct
FROM retention
GROUP BY install_date
ORDER BY install_date;
