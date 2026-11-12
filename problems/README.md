# SQL problem set (PostgreSQL)

Đề được nhóm theo **topic**: `problems/<topic>/<slug>/`. Web hiển thị: Problems → topic → danh sách đề → trang làm bài. Toàn bộ nội dung học viên thấy (title, statement, dataset) bằng **tiếng Anh**; dialect **PostgreSQL 16**.

Dataset (ví điện tử, chuỗi cửa hàng giày, log truy cập, ngân sách phòng ban) là dữ liệu giả, sinh bằng `scripts/authoring/gen_sql_datasets.py` (seed cố định, số tiền là USD nguyên). **Không sửa CSV bằng tay/Excel**: Excel đổi ngày `2025-11-05` thành `11/5/2025` và làm hỏng file. Muốn đổi dữ liệu → sửa generator rồi chạy lại:

```bash
python scripts/authoring/gen_sql_datasets.py --root problems
```

## Thêm topic / đề

1. Topic mới: tạo `problems/<topic-slug>/topic.yaml`:

   ```yaml
   slug: intro-to-sql            # = tên thư mục, kebab-case
   title: "Introduction to SQL"
   order: 0                      # thứ tự hiển thị, không trùng topic khác
   description: "SELECT, WHERE, ORDER BY, LIMIT and basic functions."
   ```

2. Đề mới: `problems/<topic-slug>/<type>-<NNN>-<slug>/` (số `NNN` duy nhất toàn repo), đủ `problem.yaml`, `statement.md`, `starter.sql`, `solution.sql`, `wrong_solutions/`, `data/{visible,hidden_1,...}/`.
3. Chạy `python scripts/validate_problems.py problems/` (cần `GRADER_PG_DSN`, xem README gốc).

## 1. Joins & Unions (`joins-and-unions/`)

Combine tables with INNER, LEFT, FULL and SELF JOIN, handle NULLs from outer joins, and stack results with UNION / UNION ALL.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-001-revenue-by-category` | Revenue by Category | easy | inner-join, group-by |
| `sql-002-users-without-success-txn` | Users Without a Successful Payment | easy | left-join, anti-join, null-handling |
| `sql-003-spending-per-user` | Total Spending for Every User | medium | left-join, coalesce, group-by |
| `sql-004-referral-self-join` | Who Referred Whom? | medium | self-join, left-join |
| `sql-005-combine-sales-channels` | Combine Online and Offline Orders | easy | union-all |
| `sql-006-monthly-unique-visitors` | Unique Visitors in January 2026 | easy | union-distinct, date-filter |
| `sql-007-budget-vs-actual` | Budget vs Actual Spend | medium | full-join, coalesce |

## 2. Subqueries & CTEs (`subqueries-and-ctes/`)

Scalar and correlated subqueries, multi-step logic with WITH (CTEs), and ranking with window functions.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-008-above-average-txn` | Transactions Above the Average | easy | scalar-subquery, where |
| `sql-009-above-user-average` | Transactions Above the User's Own Average | medium | correlated-subquery, subquery-in-select |
| `sql-010-merchants-above-avg-revenue` | Merchants With Above-Average Revenue | medium | cte, two-level-aggregation |
| `sql-011-top3-spenders-rank` | Top 3 Spenders (With Ties) | medium | multiple-cte, rank, ties |

## 3. Cohort & RFM Analysis (`cohort-and-rfm-analysis/`)

Customer analytics in SQL: monthly cohort retention and RFM scoring with date functions, CTEs and NTILE.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-012-monthly-cohort-retention` | Monthly Cohort Retention | hard | cohort, cte, date-functions |
| `sql-013-rfm-scores` | RFM Scores per Customer | hard | rfm, ntile, cte |

## Lời giải sai sẽ bị bắt

Mỗi đề có `wrong_solutions/` (expected verdict = WA), dùng làm regression test cho checker.

**sql-001-revenue-by-category**
- `left_join_keeps_orphan_merchant`: LEFT JOIN from transactions -> an extra row with category = NULL for merchants that do not exist
- `missing_status_filter`: Forgets to filter status = 'success'

**sql-002-users-without-success-txn**
- `ignore_status`: Ignores status -> misses users who only have failed/refunded transactions
- `not_in_with_null`: NOT IN with a subquery that returns NULL -> 0 rows as soon as one user_id is NULL
- `status_filter_in_where`: Puts status = 'success' in WHERE after the LEFT JOIN -> always 0 rows

**sql-003-spending-per-user**
- `count_star`: COUNT(*) instead of COUNT(t.txn_id) -> users without transactions are counted as 1
- `inner_join_drops_users`: INNER JOIN -> users without transactions disappear
- `no_coalesce`: No COALESCE -> total_spent is NULL instead of 0

**sql-004-referral-self-join**
- `inner_self_join`: INNER JOIN -> users without a referrer disappear
- `reversed_join_condition`: Reversed join condition (u.user_id = r.referrer_id) -> returns the people a user referred, not their referrer

**sql-005-combine-sales-channels**
- `union_distinct`: UNION (DISTINCT) -> identical orders inside the same table are lost

**sql-006-monthly-unique-visitors**
- `exclusive_month_end`: visit_date < '2026-01-31' -> the last day of the month is lost
- `filter_only_second_select`: WHERE only on the second SELECT -> app visits outside January leak in
- `union_all_keeps_duplicates`: UNION ALL -> duplicate rows remain

**sql-007-budget-vs-actual**
- `department_without_coalesce`: FULL JOIN but selects b.department -> NULL for departments that only exist in dept_actual
- `left_join_only`: LEFT JOIN -> departments that only have spend are lost
- `variance_null`: No COALESCE when computing variance -> NULL

**sql-008-above-average-txn**
- `avg_over_all_status`: Average over every transaction (failed/refunded included)
- `outer_missing_status`: Forgets the status filter in the outer query -> failed transactions leak in

**sql-009-above-user-average**
- `global_average`: Compares with the overall average instead of the user's own average
- `greater_or_equal`: Uses >= -> users with a single transaction (amount = average) slip in
- `inner_avg_without_status`: The correlated subquery does not filter status -> failed transactions drag the average

**sql-010-merchants-above-avg-revenue**
- `avg_includes_orphan_merchant`: Average computed from transactions without joining merchants -> unknown merchants skew the average
- `compare_with_avg_txn_amount`: Compares merchant revenue with the average of a single transaction (wrong aggregation level)

**sql-011-top3-spenders-rank**
- `dense_rank`: DENSE_RANK -> too many users at rank 3 when there is a tie above
- `limit_3`: ORDER BY ... LIMIT 3 -> users tied at rank 3 are cut off
- `row_number`: ROW_NUMBER -> tied users are cut off

**sql-012-monthly-cohort-retention**
- `cohort_includes_failed`: Cohort is based on every transaction (failed included) -> users land in the wrong cohort
- `count_txn_not_users`: Counts transactions instead of distinct users
- `month_number_by_30_days`: month_number = days / 30 -> wrong at month boundaries (Jan 31 -> Feb 1 gives 0)

**sql-013-rfm-scores**
- `no_cleaning`: Does not filter status -> failed/refunded transactions leak into R, F and M
- `recency_order_asc`: Orders recency ascending -> the most recent customers get score 1 (reversed)
- `snapshot_without_plus_one`: snapshot_date = MAX(txn_date) (forgets + 1 day) -> recency is off by one

## Ghi chú cho checker / sync_problems.py

- `problem.yaml` khai báo `dialect: postgres` và `tables` (kiểu PostgreSQL từng cột). Checker load CSV theo schema này, không auto-detect.
- CSV: NULL = ô rỗng.
- PostgreSQL trả `NUMERIC` (Python `Decimal`) cho `SUM(bigint)`, `AVG(...)`, `ROUND(x, 2)`; normalize chuyển về float và so sánh với `float_tolerance`.
- Expected output không lưu trong repo: `sync_problems.py` chạy `solution.sql` trên PostgreSQL cho từng dataset.
- Hàm khác DuckDB hay gặp: `TO_CHAR(d, 'YYYY-MM')` (thay `strftime`), `date_a - date_b` = số ngày (thay `date_diff('day', ...)`), `d + 1` / `d + INTERVAL '1 day'`, `DATE_TRUNC` trả TIMESTAMP (cast `::date` khi cần), số tháng = `EXTRACT(YEAR ...) * 12 + EXTRACT(MONTH ...)`.
