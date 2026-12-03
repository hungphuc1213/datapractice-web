# All Enrollments of Data-Track Learners

> Topic: **Subqueries & CTEs** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **LearnLoop**, an online-course marketplace where learners buy self-paced courses in five tracks: Data, Design, Marketing, Coding and Language. The data contains learners, courses and enrollments (one course per enrollment). The Growth team wants to study the full learning history of learners who have paid for a Data course, to see which other tracks they also take.

## Data

**`enrollments`**

| Column | Type | Description |
|---|---|---|
| `enrollment_id` | INTEGER | Enrollment ID (primary key, unique) |
| `learner_id` | INTEGER | Learner who enrolled (FK → `learners.learner_id`), **NULL when the seat was redeemed with a gift code** |
| `course_id` | INTEGER | Course (FK → `courses.course_id`) |
| `track` | TEXT | Track of the course (same value as `courses.track`), e.g. `'Data'`, `'Design'` |
| `paid_amount` | INTEGER | Amount paid in USD, always > 0 (can differ from `list_price` because of coupons or team seats) |
| `enrolled_on` | DATE | Enrollment date |
| `status` | TEXT | `'paid'` / `'refunded'` |

## Requirements

- Find the learners who have **at least one paid enrollment** in the track `'Data'`.
- Return **all paid enrollments** of these learners, in every track (not only their Data enrollments).
- A **paid** enrollment is one with `status = 'paid'`. A learner whose Data enrollments were all refunded has **not** bought a Data course.
- Each enrollment must appear **exactly once**, even if the learner bought several Data courses.
- Gift-code enrollments (`learner_id` IS NULL) do not belong to any learner and must not be returned.
- Practise: solve it with `WHERE learner_id IN (subquery)`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `enrollment_id` | Enrollment ID |
| 2 | `learner_id` | Learner ID |
| 3 | `track` | Track of the enrollment |
| 4 | `paid_amount` | Amount paid |
| 5 | `enrolled_on` | Enrollment date |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (13/13 rows)

| enrollment_id | learner_id | track | paid_amount | enrolled_on |
|---|---|---|---|---|
| 101 | 1 | Data | 150 | 2026-01-04 |
| 102 | 1 | Marketing | 50 | 2026-01-09 |
| 109 | 1 | Data | 120 | 2026-02-08 |
| 120 | 1 | Coding | 55 | 2026-03-25 |
| 103 | 2 | Design | 90 | 2026-01-11 |
| 107 | 2 | Data | 60 | 2026-02-02 |
| 115 | 2 | Design | 60 | 2026-03-03 |
| 108 | 5 | Marketing | 50 | 2026-02-05 |
| 114 | 5 | Data | 150 | 2026-03-01 |
| 110 | 6 | Design | 90 | 2026-02-12 |
| 117 | 6 | Data | 60 | 2026-03-10 |
| 112 | 7 | Marketing | 35 | 2026-02-18 |
| 119 | 7 | Data | 120 | 2026-03-18 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
