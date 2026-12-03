## Hướng làm

1. CTE `paid_enrollments`: giữ các dòng đã trả tiền và quy ngày về tháng bằng `DATE_TRUNC('month', ...)`.
2. Dựng lịch đầy đủ bằng `generate_series(min_month, max_month, INTERVAL '1 month')` và cross join với các mảng, để tháng không có doanh số vẫn tồn tại (doanh thu 0).
3. Tổng hợp doanh thu theo (mảng, tháng) bằng LEFT JOIN và `COALESCE(SUM(...), 0)`.
4. `LAG(revenue) OVER (PARTITION BY track ORDER BY month_start)` cho tháng trước của cùng mảng; trừ đi để ra mức thay đổi so với tháng trước.

## Câu truy vấn mẫu

```sql
WITH paid_enrollments AS (
    SELECT
        track,
        DATE_TRUNC('month', enrolled_on)::date AS month_start,
        paid_amount
    FROM enrollments
    WHERE status = 'paid'
),

calendar AS (
    SELECT gs::date AS month_start
    FROM generate_series(
        (SELECT MIN(month_start) FROM paid_enrollments),
        (SELECT MAX(month_start) FROM paid_enrollments),
        INTERVAL '1 month'
    ) AS gs
),

tracks AS (
    SELECT DISTINCT track
    FROM paid_enrollments
),

monthly_revenue AS (
    SELECT
        t.track,
        cal.month_start,
        COALESCE(SUM(pe.paid_amount), 0) AS revenue
    FROM tracks t
    CROSS JOIN calendar cal
    LEFT JOIN paid_enrollments pe
        ON pe.track = t.track
       AND pe.month_start = cal.month_start
    GROUP BY t.track, cal.month_start
),

with_prev AS (
    SELECT
        track,
        month_start,
        revenue,
        LAG(revenue) OVER (PARTITION BY track ORDER BY month_start) AS prev_month_revenue
    FROM monthly_revenue
)

SELECT
    track,
    TO_CHAR(month_start, 'YYYY-MM') AS month,
    revenue,
    prev_month_revenue,
    revenue - prev_month_revenue AS mom_change
FROM with_prev
ORDER BY track, month;
```

## Lỗi thường gặp

- Quên status = 'paid' → lượt ghi danh bị hoàn tiền bị tính vào doanh thu
- LAG không có PARTITION BY track → tháng đầu của một mảng lấy tháng cuối của mảng trước
- Không có lịch → thiếu các tháng không có doanh số và LAG so với một tháng cũ hơn

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
