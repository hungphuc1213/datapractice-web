# Highly Engaged Learners (Derived Table)

> Topic: **Subqueries & CTEs** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **LearnLoop**, an online-course marketplace where learners buy self-paced courses in five tracks: Data, Design, Marketing, Coding and Language. The data contains learners, courses and enrollments (one course per enrollment). The Community team wants to invite committed learners to a private mentoring club. A learner is committed when they enroll often **and** invest enough money.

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

- Only use **paid** enrollments (`status = 'paid'`) that belong to a learner (`learner_id` IS NOT NULL).
- For each learner compute `paid_enrollments` = number of paid enrollments and `total_paid` = sum of `paid_amount` of those enrollments.
- Keep the learners with **`paid_enrollments >= 3` AND `total_paid >= 200`** (both boundaries are inclusive).
- The thresholds apply to the **aggregated** values, not to individual enrollments (a learner with three enrollments of 70 USD qualifies).
- Practise: aggregate inside a **subquery in `FROM`** (derived table), then filter and join `learners` in the outer query to get `full_name`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `learner_id` | Learner ID |
| 2 | `full_name` | Full name |
| 3 | `paid_enrollments` | Number of paid enrollments |
| 4 | `total_paid` | Total paid amount |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (2/2 rows)

| learner_id | full_name | paid_enrollments | total_paid |
|---|---|---|---|
| 1 | Linh Tran | 4 | 375 |
| 2 | Arjun Mehta | 3 | 210 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
