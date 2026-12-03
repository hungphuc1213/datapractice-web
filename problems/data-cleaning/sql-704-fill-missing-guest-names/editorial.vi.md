## Hướng làm

1. Coi tên chỉ toàn dấu cách là thiếu: `NULLIF(TRIM(guest_name), '')` biến nó thành NULL.
2. Sửa chữ hoa thường bằng `INITCAP`, rồi điền chỗ trống: `COALESCE(..., 'Unknown Guest')`.
3. Đánh dấu các dòng đã được điền bằng `CASE` trên cùng phép thử NULLIF: 1 nếu đã điền, ngược lại 0.

## Câu truy vấn mẫu

```sql
SELECT
    booking_id,
    COALESCE(INITCAP(NULLIF(TRIM(guest_name), '')), 'Unknown Guest') AS guest_name,
    CASE
        WHEN NULLIF(TRIM(guest_name), '') IS NULL THEN 1
        ELSE 0
    END AS name_filled
FROM bookings;
```

## Lỗi thường gặp

- COALESCE mà không có NULLIF → tên rỗng vẫn rỗng và không được đánh dấu
- Quên INITCAP → 'marco bellini' và 'LINH PHAM' giữ nguyên chữ hoa thường sai
- NULLIF(guest_name, '') không có TRIM → tên toàn dấu cách không được coi là rỗng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
