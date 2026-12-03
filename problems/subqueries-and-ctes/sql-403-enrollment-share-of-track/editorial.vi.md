## Hướng làm

1. Với mỗi lượt ghi danh đã trả tiền, tính tổng của mảng bằng một subquery tương quan trong SELECT: `SUM(paid_amount)` của các lượt đã trả tiền **cùng mảng**.
2. Tỉ trọng = `100.0 * paid_amount / track_total`; `100.0` giúp tránh chia số nguyên. Làm tròn 2 chữ số thập phân.
3. Lọc lượt đã trả tiền ở cả truy vấn ngoài và các subquery, nếu không lượt bị hoàn tiền sẽ làm tổng phình ra.

## Câu truy vấn mẫu

```sql
SELECT
    e.enrollment_id,
    e.track,
    e.paid_amount,
    (
        SELECT SUM(e2.paid_amount)
        FROM enrollments e2
        WHERE e2.track = e.track
          AND e2.status = 'paid'
    ) AS track_total,
    ROUND(100.0 * e.paid_amount / (
        SELECT SUM(e3.paid_amount)
        FROM enrollments e3
        WHERE e3.track = e.track
          AND e3.status = 'paid'
    ), 2) AS pct_of_track
FROM enrollments e
WHERE e.status = 'paid'
ORDER BY e.track, e.enrollment_id;
```

## Lỗi thường gặp

- 100 * paid_amount / total với số nguyên → phần trăm bị cắt (33 thay vì 33.33)
- Subquery không tương quan → chia cho doanh thu của toàn sàn, không phải của mảng
- Subquery không lọc status → lượt ghi danh bị hoàn tiền làm phình track_total

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
