## Hướng làm

1. Bản trùng y hệt có cùng giá trị ở mọi cột nghiệp vụ, nên `GROUP BY` tất cả các cột đó trừ mã và `created_at` (bản gửi lại nhận timestamp mới).
2. Giữ các nhóm có nhiều hơn một dòng: `HAVING COUNT(*) > 1`.
3. Dòng cần giữ là mã nhỏ nhất: `MIN(booking_id)`. Liệt kê mọi mã bằng `STRING_AGG(booking_id::TEXT, ',' ORDER BY booking_id)`.
4. So sánh giá trị gốc: ở đây 'anna' và 'Anna' khác nhau vì đề yêu cầu bản sao y hệt.

## Câu truy vấn mẫu

```sql
SELECT
    MIN(booking_id)                                       AS keep_booking_id,
    COUNT(*)                                              AS copies,
    STRING_AGG(booking_id::TEXT, ',' ORDER BY booking_id) AS duplicate_booking_ids
FROM bookings
GROUP BY guest_id, guest_name, nationality, hotel_id, booking_status, nightly_rate, check_in
HAVING COUNT(*) > 1;
```

## Lỗi thường gặp

- Chỉ nhóm theo guest_id và hotel_id → các lượt đặt khác nhau ở cùng khách sạn bị coi là trùng
- Nhóm cả theo created_at → không phát hiện được các bản gửi lại (vài giây sau đó)
- So sánh tên / quốc tịch / trạng thái sau LOWER(TRIM()) → các dòng chỉ khác chữ hoa thường hoặc khoảng trắng bị gộp sai

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
