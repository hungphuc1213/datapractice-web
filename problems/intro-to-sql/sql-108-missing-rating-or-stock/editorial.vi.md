## Hướng làm

1. Chỉ sản phẩm mới: `launch_year > 2020`.
2. Thiếu nghĩa là NULL, và NULL phải kiểm tra bằng `IS NULL` (`= NULL` không bao giờ khớp).
3. Một sản phẩm đạt khi thiếu điểm đánh giá **hoặc** tồn kho: `(rating IS NULL OR stock_qty IS NULL)`.
4. Giữ OR trong dấu ngoặc để bộ lọc năm áp dụng cho cả hai trường hợp.

## Câu truy vấn mẫu

```sql
SELECT
    product_id,
    product_name,
    launch_year,
    rating,
    stock_qty
FROM products
WHERE launch_year > 2020
  AND (rating IS NULL OR stock_qty IS NULL);
```

## Lỗi thường gặp

- AND thay cho OR → chỉ lấy sản phẩm thiếu cả hai giá trị
- Dùng = NULL → điều kiện không bao giờ đúng, 0 dòng
- Không có ngoặc → sản phẩm cũ có tồn kho NULL lọt vào

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
