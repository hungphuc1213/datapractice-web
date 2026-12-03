## Hướng làm

1. Chuẩn hóa tên: `TRIM` bỏ khoảng trắng hai đầu và `LOWER` bỏ qua chữ hoa thường, nên ' Anna Le ' và 'anna le' được tính là một khách.
2. Bỏ qua tên NULL và rỗng: `NULLIF(TRIM(guest_name), '') IS NOT NULL`.
3. Nhóm theo biểu thức **đã chuẩn hóa** và giữ các tên xuất hiện nhiều hơn một lần: `HAVING COUNT(*) > 1`.

## Câu truy vấn mẫu

```sql
SELECT
    LOWER(TRIM(guest_name)) AS clean_name,
    COUNT(*)                AS booking_count
FROM bookings
WHERE NULLIF(TRIM(guest_name), '') IS NOT NULL   -- ignore NULL and blank names
GROUP BY LOWER(TRIM(guest_name))
HAVING COUNT(*) > 1;
```

## Lỗi thường gặp

- Nhóm theo guest_name gốc → 'Linh Pham' và 'LINH PHAM' không được coi là cùng tên
- Không loại tên NULL / rỗng → thêm dòng cho nhóm NULL và nhóm ''
- LOWER mà không TRIM → các tên chỉ khác khoảng trắng đầu/cuối bị tách riêng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
