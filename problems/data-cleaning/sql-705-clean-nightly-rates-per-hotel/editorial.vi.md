## Hướng làm

1. CTE: làm sạch giá của mỗi lượt đặt. NULL hoặc âm là không hợp lệ → dùng 0 và đánh dấu 1; giá 0 (voucher) là hợp lệ.
2. Mọi khách sạn phải xuất hiện, nên bắt đầu từ `hotels` và `LEFT JOIN` các lượt đặt đã làm sạch.
3. Đếm lượt đặt bằng `COUNT(b.hotel_id)` (0 với khách sạn không có lượt đặt) và bọc các tổng trong `COALESCE(..., 0)`.

## Câu truy vấn mẫu

```sql
WITH clean_bookings AS (
    SELECT
        hotel_id,
        CASE
            WHEN nightly_rate IS NULL OR nightly_rate < 0 THEN 0
            ELSE nightly_rate
        END AS clean_rate,
        CASE
            WHEN nightly_rate IS NULL OR nightly_rate < 0 THEN 1
            ELSE 0
        END AS is_invalid
    FROM bookings
)

SELECT
    h.hotel_id,
    h.hotel_name,
    COUNT(b.hotel_id)              AS booking_count,
    COALESCE(SUM(b.is_invalid), 0) AS invalid_rate_count,
    COALESCE(SUM(b.clean_rate), 0) AS clean_rate_total
FROM hotels h
LEFT JOIN clean_bookings b
    ON b.hotel_id = h.hotel_id
GROUP BY h.hotel_id, h.hotel_name;
```

## Lỗi thường gặp

- Chỉ dùng COALESCE(nightly_rate, 0) → giá âm vẫn bị cộng vào tổng
- INNER JOIN → khách sạn không có lượt đặt biến mất thay vì hiện số 0
- Coi giá 0 (đêm voucher) là không hợp lệ

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
