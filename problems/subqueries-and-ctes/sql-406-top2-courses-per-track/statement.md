# Top 2 Courses per Track (With Ties)

> Topic: **Subqueries & CTEs** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **LearnLoop**, an online-course marketplace where learners buy self-paced courses in five tracks: Data, Design, Marketing, Coding and Language. The data contains learners, courses and enrollments (one course per enrollment). The Merchandising team wants the best-selling courses of every track for the homepage, together with how much of the track revenue each of them brings.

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

**`courses`**

| Column | Type | Description |
|---|---|---|
| `course_id` | INTEGER | Course ID (primary key) |
| `title` | TEXT | Course title |
| `track` | TEXT | Learning track: `'Data'`, `'Design'`, `'Marketing'`, `'Coding'` or `'Language'` |
| `instructor` | TEXT | Instructor name |
| `list_price` | INTEGER | Current list price in USD |

## Requirements

- Only use **paid** enrollments (`status = 'paid'`), including gift-code enrollments. Take `track`, `title` and `instructor` from `courses`.
- `revenue` of a course = sum of `paid_amount` of its paid enrollments. Courses without any paid enrollment are not ranked.
- Within **each track**, rank courses with **`DENSE_RANK()`** by `revenue`, highest first: equal revenue → same rank, and the next rank is **not** skipped (e.g. 1, 1, 2).
- Keep every course with `course_rank <= 2` (a track can return more than 2 courses when there are ties, or only 1 course if it has a single ranked course).
- `share_pct` = `100 * revenue / track_revenue`, **rounded to 2 decimals**, where `track_revenue` is the paid revenue of **all ranked courses of the track** (not only the top ones).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `track` | Track |
| 2 | `course_id` | Course ID |
| 3 | `title` | Course title |
| 4 | `instructor` | Instructor |
| 5 | `revenue` | Paid revenue of the course |
| 6 | `course_rank` | Rank from `DENSE_RANK()` within the track |
| 7 | `share_pct` | Share of the track revenue, in %, 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (9/9 rows)

| track | course_id | title | instructor | revenue | course_rank | share_pct |
|---|---|---|---|---|---|---|
| Coding | 9 | Git and Terminal Basics | Samir Haddad | 120 | 1 | 68.57 |
| Coding | 10 | JavaScript Mini Projects | Samir Haddad | 55 | 2 | 31.43 |
| Data | 2 | Dashboard Storytelling | Marco Bellini | 300 | 1 | 45.45 |
| Data | 3 | Python for Analysts | Priya Raman | 240 | 2 | 36.36 |
| Design | 4 | Figma Essentials | Lea Dubois | 135 | 1 | 42.86 |
| Design | 5 | Color Theory Lab | Tomas Herrera | 90 | 2 | 28.57 |
| Design | 6 | UX Research Sprint | Lea Dubois | 90 | 2 | 28.57 |
| Marketing | 7 | SEO Playbook | Grace Lim | 85 | 1 | 50.00 |
| Marketing | 8 | Email Funnels | Owen Fitzgerald | 85 | 1 | 50.00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
