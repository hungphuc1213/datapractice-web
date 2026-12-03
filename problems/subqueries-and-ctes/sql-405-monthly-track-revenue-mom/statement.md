# Month-over-Month Revenue per Track

> Topic: **Subqueries & CTEs** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **LearnLoop**, an online-course marketplace where learners buy self-paced courses in five tracks: Data, Design, Marketing, Coding and Language. The data contains learners, courses and enrollments (one course per enrollment). The Finance team wants a monthly revenue report per track with the change versus the previous month. Months without sales must still appear (with revenue 0) so the trend is not misleading.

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

- Only use **paid** enrollments (`status = 'paid'`), including gift-code enrollments.
- **Tracks**: every track that has at least one paid enrollment.
- **Calendar**: every calendar month from the month of the **earliest** paid enrollment to the month of the **latest** paid enrollment (over all tracks), with no gaps.
- Return one row for **every track × every calendar month**. `revenue` = sum of `paid_amount` of the paid enrollments of that track in that month, **0** if there are none.
- `prev_month_revenue` = `revenue` of the same track in the **previous calendar month**; NULL for the first calendar month.
- `mom_change` = `revenue - prev_month_revenue` (NULL when `prev_month_revenue` is NULL).
- `month` is TEXT in the format `'YYYY-MM'`, e.g. `'2026-01'`.
- Useful PostgreSQL: `DATE_TRUNC('month', d)::date`, `generate_series(start, stop, INTERVAL '1 month')`, `TO_CHAR(d, 'YYYY-MM')`, `LAG(x) OVER (PARTITION BY ... ORDER BY ...)`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `track` | Track |
| 2 | `month` | Month, `'YYYY-MM'` |
| 3 | `revenue` | Paid revenue of the month (0 if none) |
| 4 | `prev_month_revenue` | Revenue of the previous calendar month, NULL for the first month |
| 5 | `mom_change` | `revenue - prev_month_revenue` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (12/12 rows)

| track | month | revenue | prev_month_revenue | mom_change |
|---|---|---|---|---|
| Coding | 2026-01 | 40 | NULL | NULL |
| Coding | 2026-02 | 0 | 40 | -40 |
| Coding | 2026-03 | 135 | 0 | 135 |
| Data | 2026-01 | 150 | NULL | NULL |
| Data | 2026-02 | 180 | 150 | 30 |
| Data | 2026-03 | 330 | 180 | 150 |
| Design | 2026-01 | 120 | NULL | NULL |
| Design | 2026-02 | 135 | 120 | 15 |
| Design | 2026-03 | 60 | 135 | -75 |
| Marketing | 2026-01 | 50 | NULL | NULL |
| Marketing | 2026-02 | 85 | 50 | 35 |
| Marketing | 2026-03 | 35 | 85 | -50 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
