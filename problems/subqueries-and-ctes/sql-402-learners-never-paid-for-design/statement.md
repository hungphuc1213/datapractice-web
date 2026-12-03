# Learners Who Never Paid for a Design Course

> Topic: **Subqueries & CTEs** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **LearnLoop**, an online-course marketplace where learners buy self-paced courses in five tracks: Data, Design, Marketing, Coding and Language. The data contains learners, courses and enrollments (one course per enrollment). The Design faculty is launching a free taster lesson for learners who have never paid for anything in the `'Design'` track.

## Data

**`learners`**

| Column | Type | Description |
|---|---|---|
| `learner_id` | INTEGER | Learner ID (primary key) |
| `full_name` | TEXT | Full name |
| `country_code` | TEXT | Two-letter country code, e.g. `'VN'`, `'SG'` |
| `signup_date` | DATE | Account sign-up date |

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

- List every learner in `learners` who has **no paid enrollment** in the track `'Design'`.
- A **paid** enrollment is one with `status = 'paid'`.
- Learners with **no enrollments at all** have never paid for Design → they must appear.
- Learners whose Design enrollments were **all refunded** have never paid for Design → they must appear.
- Note: `enrollments.learner_id` can be NULL (gift-code seats). Gift-code enrollments do not belong to any learner.
- Practise: solve it with `NOT EXISTS` (think about what `NOT IN` does when the subquery returns a NULL).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `learner_id` | Learner ID |
| 2 | `full_name` | Full name |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (6/6 rows)

| learner_id | full_name |
|---|---|
| 1 | Linh Tran |
| 5 | Maya Santos |
| 7 | Chloe Tan |
| 8 | Putri Wulandari |
| 9 | Niran Chaiyaporn |
| 10 | Duc Pham |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
