## Hướng làm

1. CTE 1: doanh thu mỗi khóa từ các lượt đã trả tiền, join với `courses` để lấy mảng, tên khóa và giảng viên.
2. CTE 2: `DENSE_RANK() OVER (PARTITION BY track ORDER BY revenue DESC)` xếp hạng khóa trong mỗi mảng; bằng nhau thì cùng hạng và khóa tiếp theo không bị bỏ qua.
3. Trong cùng CTE, `SUM(revenue) OVER (PARTITION BY track)` cho doanh thu của cả mảng để tính tỉ trọng.
4. Giữ `course_rank <= 2` và tính `share_pct = 100.0 * revenue / track_revenue` (trên cả mảng, không chỉ các khóa top).

## Câu truy vấn mẫu

```sql
WITH course_revenue AS (
    SELECT
        c.track,
        c.course_id,
        c.title,
        c.instructor,
        SUM(e.paid_amount) AS revenue
    FROM enrollments e
    INNER JOIN courses c
        ON c.course_id = e.course_id
    WHERE e.status = 'paid'
    GROUP BY c.track, c.course_id, c.title, c.instructor
),

ranked_courses AS (
    SELECT
        track,
        course_id,
        title,
        instructor,
        revenue,
        DENSE_RANK() OVER (PARTITION BY track ORDER BY revenue DESC) AS course_rank,
        SUM(revenue) OVER (PARTITION BY track) AS track_revenue
    FROM course_revenue
)

SELECT
    track,
    course_id,
    title,
    instructor,
    revenue,
    course_rank,
    ROUND(100.0 * revenue / track_revenue, 2) AS share_pct
FROM ranked_courses
WHERE course_rank <= 2
ORDER BY track, course_rank, course_id;
```

## Lỗi thường gặp

- DENSE_RANK không có PARTITION BY track → xếp hạng khóa trên toàn sàn
- RANK() → sau khi bằng nhau ở hạng 1, khóa tiếp theo bị hạng 3 và bị loại
- Lọc các khóa top trước rồi mới cộng → share_pct chỉ tính trên các khóa top

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
