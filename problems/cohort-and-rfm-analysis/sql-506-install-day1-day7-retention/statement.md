# Day-1 and Day-7 Retention of Install Cohorts

> Topic: **Cohort & RFM Analysis** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Fluentio, a language-learning mobile app. The `lesson_events` table logs app installs, lesson starts and completions, reinstalls and uninstalls. The Product team groups learners into **daily install cohorts** and tracks the classic Day-1 and Day-7 retention: did the learner come back and study the day after installing, and one week later?

## Data

**`lesson_events`**

| Column | Type | Description |
|---|---|---|
| `event_id` | INTEGER | Event ID (primary key, unique) |
| `learner_id` | INTEGER | Learner, may be NULL (tracking error) |
| `event_type` | TEXT | `'install'` / `'lesson_start'` / `'lesson_complete'` / `'reinstall'` / `'uninstall'` |
| `event_date` | DATE | Date of the event |

## Requirements

- Ignore events whose `learner_id` is NULL.
- `install_date` (the learner's cohort) = date of the learner's **first** `'install'` event. A later `'install'` (e.g. on a second device) or a `'reinstall'` does not change the cohort. Learners without any `'install'` event belong to no cohort and are ignored.
- A learner is **active on a day** if they have at least one `'lesson_start'` or `'lesson_complete'` event on that date. `'install'`, `'reinstall'` and `'uninstall'` events are **not** activity.
- **Day-N retained**: the learner is active on exactly `install_date + N` (Day 1 = the day after the install, Day 7 = seven days after). Activity on other days (e.g. day 3, or day 8) does not count for Day 1 / Day 7.
- `cohort_size` = number of learners in the cohort. `d1_learners` / `d7_learners` = number of **distinct** retained learners.
- `d1_retention_pct = ROUND(d1_learners * 100.0 / cohort_size, 2)`, same for `d7_retention_pct`. Cohorts with nobody retained show `0` learners and `0.00` %.
- One row per `install_date` that has at least one learner.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `install_date` | DATE |
| 2 | `cohort_size` | Learners who first installed on that date |
| 3 | `d1_learners` | Learners active on day 1 |
| 4 | `d7_learners` | Learners active on day 7 |
| 5 | `d1_retention_pct` | Percentage, 2 decimals |
| 6 | `d7_retention_pct` | Percentage, 2 decimals |

**Sorting:** `install_date` ascending.

## Example output on the sample data (4/4 rows)

| install_date | cohort_size | d1_learners | d7_learners | d1_retention_pct | d7_retention_pct |
|---|---|---|---|---|---|
| 2026-03-01 | 3 | 1 | 2 | 33.33 | 66.67 |
| 2026-03-02 | 3 | 1 | 1 | 33.33 | 33.33 |
| 2026-03-03 | 2 | 1 | 1 | 50.00 | 50.00 |
| 2026-03-04 | 1 | 1 | 0 | 100.00 | 0.00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
