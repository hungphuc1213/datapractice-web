## Hướng làm

1. Chuẩn hóa trước khi so sánh: `LOWER(REPLACE(TRIM(nationality), '.', ''))` bỏ khoảng trắng, dấu chấm và chữ hoa thường ('V.N.' → 'vn').
2. Gộp mọi cách viết của cùng một quốc gia về một tên bằng `CASE ... IN (...)`: Vietnam, South Korea, Japan.
3. Giá trị không được ánh xạ giữ nguyên như cũ (`ELSE nationality`), không bị đổi thành 'Other'.

## Câu truy vấn mẫu

```sql
SELECT
    booking_id,
    nationality,
    CASE
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('vietnam', 'viet nam', 'vn')                                THEN 'Vietnam'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('south korea', 'korea, south', 'republic of korea', 'kr')   THEN 'South Korea'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('japan', 'jp')                                              THEN 'Japan'
        ELSE nationality
    END AS nationality_clean
FROM bookings;
```

## Lỗi thường gặp

- Không xóa dấu chấm → 'K.R.' và 'V.N.' giữ nguyên
- Thay mọi giá trị không được ánh xạ bằng 'Other' thay vì giữ nguyên
- Chuẩn hóa mà không TRIM → ' vietnam ' và ' KOREA, SOUTH' không được nhận ra

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
