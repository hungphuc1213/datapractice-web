# Subquery & CTE

Nhiều câu hỏi cần một con số phải tính trước: "chuyến có fare trên **mức trung bình**", "học viên **chưa từng** thanh toán", "**top 2** khóa học mỗi track". **Subquery** là query nằm bên trong query khác; **CTE** (`WITH`) đặt tên cho query bên trong để cả câu đọc được từ trên xuống.

Ví dụ: `enrollments(enrollment_id, learner_id, course_id, track, paid_amount, enrolled_at)`.

## 1. Scalar subquery: một giá trị

Subquery trả về đúng một dòng một cột thì dùng được như một con số:

```sql
SELECT enrollment_id, paid_amount
FROM enrollments
WHERE paid_amount > (SELECT AVG(paid_amount) FROM enrollments);
```

Không được viết `WHERE paid_amount > AVG(paid_amount)`: WHERE không dùng được hàm tổng hợp.

Cũng dùng được trong SELECT, ví dụ cột "tỷ trọng so với tổng":

```sql
SELECT track, SUM(paid_amount) AS revenue,
       ROUND(100.0 * SUM(paid_amount) / (SELECT SUM(paid_amount) FROM enrollments), 1) AS pct_of_total
FROM enrollments
GROUP BY track;
```

## 2. Correlated subquery: so với nhóm của chính mình

Correlated subquery tham chiếu tới dòng bên ngoài, nên được tính lại cho từng dòng:

```sql
-- Các enrollment trả cao hơn mức trung bình của CHÍNH learner đó
SELECT e.enrollment_id, e.learner_id, e.paid_amount
FROM enrollments e
WHERE e.paid_amount > (
  SELECT AVG(x.paid_amount) FROM enrollments x WHERE x.learner_id = e.learner_id
);
```

Điều kiện liên kết `x.learner_id = e.learner_id` tạo nên ý nghĩa "theo từng learner". Nếu quên, bạn đang so với trung bình của toàn bảng.

## 3. IN / EXISTS / NOT EXISTS

```sql
-- Enrollment của các learner thuộc track 'data'
SELECT * FROM enrollments
WHERE learner_id IN (SELECT learner_id FROM learners WHERE track = 'data');

-- Learner chưa từng trả tiền cho khóa design
SELECT l.learner_id
FROM learners l
WHERE NOT EXISTS (
  SELECT 1 FROM enrollments e
  WHERE e.learner_id = l.learner_id AND e.track = 'design' AND e.paid_amount > 0
);
```

- `EXISTS` chỉ kiểm tra có ít nhất một dòng hay không; `SELECT 1` là quy ước.
- Ưu tiên `NOT EXISTS` hơn `NOT IN`: `NOT IN` trả về rỗng nếu subquery có NULL.

## 4. Derived table: subquery trong FROM

```sql
SELECT AVG(courses) AS avg_courses_per_committed_learner
FROM (
  SELECT learner_id, COUNT(*) AS courses
  FROM enrollments
  GROUP BY learner_id
  HAVING COUNT(*) >= 3
) AS committed;               -- bắt buộc có alias
```

Tổng hợp hai bước ("trung bình của số khóa mỗi learner") luôn cần dạng này (hoặc CTE).

## 5. CTE với WITH: đặt tên cho từng bước

Cùng logic, đọc như một pipeline:

![Query được xây từ các bước CTE có tên](/lessons/subqueries-and-ctes/cte-pipeline.svg)

```sql
WITH per_learner AS (
  SELECT learner_id, COUNT(*) AS courses
  FROM enrollments
  GROUP BY learner_id
),
committed AS (
  SELECT * FROM per_learner WHERE courses >= 3
)
SELECT AVG(courses) AS avg_courses_per_committed_learner
FROM committed;
```

- CTE sau dùng được CTE phía trên.
- Viết và kiểm tra từng bước: chạy `SELECT * FROM per_learner` trước, rồi mới thêm bước tiếp.
- Một CTE có thể được dùng nhiều lần (ví dụ bảng theo tháng tự join với chính nó).

## 6. So sánh tháng trước (MoM) với CTE

```sql
WITH monthly AS (
  SELECT track, DATE_TRUNC('month', enrolled_at)::date AS month, SUM(paid_amount) AS revenue
  FROM enrollments
  GROUP BY 1, 2
)
SELECT track, month, revenue,
       LAG(revenue) OVER (PARTITION BY track ORDER BY month) AS prev_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (PARTITION BY track ORDER BY month))
             / NULLIF(LAG(revenue) OVER (PARTITION BY track ORDER BY month), 0), 1) AS mom_pct
FROM monthly;
```

`LAG` là window function (học ở chủ đề sau): đọc dòng liền trước trong cùng track. Tháng đầu tiên không có tháng trước nên ra NULL.

## 7. Top-N mỗi nhóm

"Top 2 khóa doanh thu cao nhất mỗi track": xếp hạng trong từng nhóm ở CTE, rồi lọc.

![Top-N mỗi nhóm với ROW_NUMBER](/lessons/subqueries-and-ctes/top-n-per-group.svg)

```sql
WITH course_rev AS (
  SELECT track, course_id, SUM(paid_amount) AS revenue
  FROM enrollments GROUP BY track, course_id
),
ranked AS (
  SELECT *, DENSE_RANK() OVER (PARTITION BY track ORDER BY revenue DESC) AS rnk
  FROM course_rev
)
SELECT track, course_id, revenue
FROM ranked
WHERE rnk <= 2;
```

Không thể lọc window function trong WHERE của cùng query (window được tính sau WHERE), vì vậy cần CTE. Chọn `ROW_NUMBER` (đúng N dòng), `RANK` hay `DENSE_RANK` (giữ đồng hạng) theo đề.

## 8. CTE đệ quy: cây phân cấp và chuỗi

```sql
WITH RECURSIVE chain AS (
  SELECT rider_id, name, invited_by, 0 AS depth      -- anchor: các gốc
  FROM riders WHERE invited_by IS NULL
  UNION ALL
  SELECT r.rider_id, r.name, r.invited_by, c.depth + 1 -- bước: con của tầng trước
  FROM riders r JOIN chain c ON r.invited_by = c.rider_id
)
SELECT * FROM chain ORDER BY depth, rider_id;
```

Phần anchor chạy một lần; phần đệ quy lặp lại tới khi không còn dòng mới.

## Checklist trước khi nộp bài

- So với một giá trị tổng hợp? Dùng scalar subquery hoặc CTE, không đặt hàm tổng hợp trong WHERE.
- So theo nhóm? Correlate theo khóa nhóm (hoặc dùng window function).
- "Chưa từng / không có bản ghi"? NOT EXISTS.
- Tổng hợp hai tầng? Derived table hoặc CTE.
- Lọc theo thứ hạng? Tính hạng trong CTE, lọc ở ngoài.
