-- Expected verdict: WA
-- Bug: Uses MAX(event_date) of installs -> learners who installed on a second device move to a later cohort
-- Bug (vi): Dùng MAX(event_date) của các lượt cài → học viên cài trên thiết bị thứ hai bị chuyển sang cohort muộn hơn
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
        MAX(event_date) AS install_date
    FROM events
    WHERE event_type = 'install'
    GROUP BY learner_id
),

active_days AS (
    SELECT DISTINCT
        learner_id,
        event_date
    FROM events
    WHERE event_type IN ('lesson_start', 'lesson_complete')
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
