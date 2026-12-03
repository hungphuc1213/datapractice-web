## Hướng làm

1. Một dòng đếm cho cả bảng: hàm tổng hợp không có GROUP BY.
2. Với cột văn bản, thiếu nghĩa là NULL **hoặc** rỗng: `COUNT(*) FILTER (WHERE NULLIF(TRIM(col), '') IS NULL)`.
3. Với cột số hoặc cột mã, thiếu đơn giản là `IS NULL`.
4. `COUNT(*)` cho tổng số dòng để đối chiếu.

## Câu truy vấn mẫu

```sql
SELECT
    COUNT(*)                                                         AS total_rows,
    COUNT(*) FILTER (WHERE guest_id IS NULL)                         AS missing_guest_id,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(guest_name), '') IS NULL)     AS missing_guest_name,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(nationality), '') IS NULL)    AS missing_nationality,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(booking_status), '') IS NULL) AS missing_booking_status,
    COUNT(*) FILTER (WHERE nightly_rate IS NULL)                     AS missing_nightly_rate,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(check_in), '') IS NULL)       AS missing_check_in
FROM bookings;
```

## Lỗi thường gặp

- COUNT(NULLIF(TRIM(col), '')) → đếm các giá trị có dữ liệu thay vì giá trị bị thiếu
- COUNT(*) - COUNT(col) → giá trị văn bản rỗng (chỉ có dấu cách) không được tính là thiếu
- SUM(CASE WHEN TRIM(col) = '' ...) → TRIM(NULL) = '' không phải TRUE, nên văn bản NULL không được đếm

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
