## Approach

1. The cohort is the **first** install date of each learner (`MIN`), because some learners install again on a second device.
2. Activity days are distinct days with a lesson event; install, uninstall and reinstall do not count as activity.
3. For each learner, flag whether they were active exactly on day +1 and exactly on day +7 (`install_date + 1`, `install_date + 7`), using `MAX(CASE ...)` over a LEFT JOIN.
4. Group by install date: cohort size, sum of flags, and retention percentages rounded to 2 decimals.

## Reference query

```sql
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
```

## Common mistakes

- Uses MAX(event_date) of installs → learners who installed on a second device move to a later cohort
- Day 7 = active on any day from day 1 to day 7 (rolling window instead of the exact day)
- Treats every non-install event as activity → a reinstall / uninstall on day 1 or day 7 counts as retained

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
