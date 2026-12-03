## Hướng làm

1. Bỏ qua các lượt đặt không có `guest_id` (khách vãng lai và đặt qua đại lý).
2. Đánh số các lượt đặt của mỗi khách từ sớm nhất: `ROW_NUMBER() OVER (PARTITION BY guest_id ORDER BY created_at, booking_id)`; booking_id phân định khi bằng nhau.
3. Giữ `rn = 1`. ROW_NUMBER đảm bảo đúng một dòng mỗi khách; RANK có thể giữ hai dòng bằng nhau.

## Câu truy vấn mẫu

```sql
WITH ranked AS (
    SELECT
        guest_id,
        booking_id,
        hotel_id,
        created_at,
        ROW_NUMBER() OVER (
            PARTITION BY guest_id
            ORDER BY created_at ASC, booking_id ASC   -- booking_id breaks ties
        ) AS rn
    FROM bookings
    WHERE guest_id IS NOT NULL
)

SELECT
    guest_id,
    booking_id,
    hotel_id,
    created_at
FROM ranked
WHERE rn = 1;
```

## Lỗi thường gặp

- Không loại guest_id NULL → thêm một dòng cho các lượt đặt không có tài khoản
- RANK() chỉ sắp theo created_at → cả hai lượt đặt được giữ khi trùng created_at sớm nhất
- Coi booking_id nhỏ nhất là bản ghi đầu tiên → sót các dòng đến trễ có created_at sớm hơn

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
