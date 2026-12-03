# Each Enrollment's Share of Its Track

> Topic: **Subqueries & CTEs** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **LearnLoop**, an online-course marketplace where learners buy self-paced courses in five tracks: Data, Design, Marketing, Coding and Language. The data contains learners, courses and enrollments (one course per enrollment). The track leads want to see, next to every enrollment, how big that payment is compared with the total revenue of its track.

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

- Only use **paid** enrollments (`status = 'paid'`), including gift-code enrollments (`learner_id` IS NULL).
- For each paid enrollment, compute `track_total` = the sum of `paid_amount` of **all paid enrollments in the same track**.
- `pct_of_track` = `100 * paid_amount / track_total`, **rounded to 2 decimals** (e.g. `33.33`). Beware of integer division.
- Refunded enrollments are neither returned nor counted in `track_total`.
- Practise: compute `track_total` with a (correlated) subquery in the `SELECT` list.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `enrollment_id` | Enrollment ID |
| 2 | `track` | Track |
| 3 | `paid_amount` | Amount paid |
| 4 | `track_total` | Total paid revenue of the track |
| 5 | `pct_of_track` | Share of the enrollment in its track, in %, 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (18/18 rows)

| enrollment_id | track | paid_amount | track_total | pct_of_track |
|---|---|---|---|---|
| 105 | Coding | 40 | 175 | 22.86 |
| 116 | Coding | 80 | 175 | 45.71 |
| 120 | Coding | 55 | 175 | 31.43 |
| 101 | Data | 150 | 660 | 22.73 |
| 107 | Data | 60 | 660 | 9.09 |
| 109 | Data | 120 | 660 | 18.18 |
| 114 | Data | 150 | 660 | 22.73 |
| 117 | Data | 60 | 660 | 9.09 |
| 119 | Data | 120 | 660 | 18.18 |
| 103 | Design | 90 | 315 | 28.57 |
| 106 | Design | 30 | 315 | 9.52 |
| 110 | Design | 90 | 315 | 28.57 |
| 113 | Design | 45 | 315 | 14.29 |
| 115 | Design | 60 | 315 | 19.05 |
| 102 | Marketing | 50 | 170 | 29.41 |
| 108 | Marketing | 50 | 170 | 29.41 |
| 112 | Marketing | 35 | 170 | 20.59 |
| 121 | Marketing | 35 | 170 | 20.59 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
