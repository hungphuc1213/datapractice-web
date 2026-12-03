## Hướng làm

1. Chỉ giữ sản phẩm mới: `WHERE launch_year >= 2022` (tính cả 2022, nên dùng `>=`).
2. Chọn hai cột tạo thành cặp: `pet_type, category`.
3. Thêm `DISTINCT` ngay sau `SELECT` để mỗi cặp (pet_type, category) chỉ xuất hiện một lần, kể cả khi nhiều sản phẩm cùng cặp.

## Câu truy vấn mẫu

```sql
SELECT DISTINCT
    pet_type,
    category
FROM products
WHERE launch_year >= 2022;
```

## Lỗi thường gặp

- Chỉ trả về các nhóm sản phẩm khác nhau (thiếu cột pet_type)
- Quên DISTINCT → cùng một cặp xuất hiện nhiều lần
- Dùng launch_year > 2022 → mất sản phẩm ra mắt năm 2022

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
