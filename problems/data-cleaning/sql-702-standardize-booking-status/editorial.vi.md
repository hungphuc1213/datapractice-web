## Hướng làm

1. Làm sạch mỗi trạng thái bằng `CASE` trên `LOWER(TRIM(booking_status))`, để chữ hoa thường và khoảng trắng hai đầu không còn ảnh hưởng.
2. Kiểm tra giá trị thiếu trước: NULL hoặc rỗng → 'Unknown'.
3. Gộp các từ đồng nghĩa về một nhãn: 'confirm' → 'Confirmed', 'canceled' → 'Cancelled', 'no show' → 'No-Show', 'checked-out' → 'Checked Out'; còn lại dùng `INITCAP`.
4. Nhóm theo nhãn đã làm sạch (dùng CTE cho dễ) và đếm số lượt đặt.

## Câu truy vấn mẫu

```sql
WITH cleaned AS (
    SELECT
        CASE
            WHEN NULLIF(TRIM(booking_status), '') IS NULL                       THEN 'Unknown'
            WHEN LOWER(TRIM(booking_status)) IN ('confirmed', 'confirm')        THEN 'Confirmed'
            WHEN LOWER(TRIM(booking_status)) IN ('cancelled', 'canceled')       THEN 'Cancelled'
            WHEN LOWER(TRIM(booking_status)) IN ('no-show', 'no show')          THEN 'No-Show'
            WHEN LOWER(TRIM(booking_status)) IN ('checked out', 'checked-out')  THEN 'Checked Out'
            ELSE INITCAP(TRIM(booking_status))
        END AS status_clean
    FROM bookings
)

SELECT
    status_clean,
    COUNT(*) AS booking_count
FROM cleaned
GROUP BY status_clean;
```

## Lỗi thường gặp

- Chỉ dùng INITCAP(TRIM(booking_status)) → 'Confirm', 'Canceled' và 'No Show' vẫn là các nhóm riêng
- Ánh xạ LOWER(booking_status) mà không TRIM → 'CONFIRMED ' và ' Confirmed' không khớp ánh xạ
- Quên quy tắc 'Unknown' → trạng thái NULL và rỗng tạo thành nhóm riêng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
