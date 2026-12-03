## Hướng làm

1. Giữ ba loại thú cưng bằng `pet_type IN ('Cat', 'Bird', 'Small Pet')`.
2. Loại hai mã giảm giá nội bộ bằng `discount_code NOT IN ('CLEAR90', 'STAFF50')`.
3. Cẩn thận: `NULL NOT IN (...)` không phải TRUE, nên sản phẩm không có mã nào sẽ biến mất. Thêm `OR discount_code IS NULL`.
4. Bọc điều kiện mã trong dấu ngoặc để kết hợp đúng với bộ lọc loại thú cưng.

## Câu truy vấn mẫu

```sql
SELECT
    product_id,
    product_name,
    pet_type,
    discount_code
FROM products
WHERE pet_type IN ('Cat', 'Bird', 'Small Pet')
  AND (discount_code NOT IN ('CLEAR90', 'STAFF50') OR discount_code IS NULL);
```

## Lỗi thường gặp

- NOT IN thuần → sản phẩm không có mã giảm giá (NULL) biến mất
- Chỉ loại 'CLEAR90' → sản phẩm STAFF50 vẫn được giữ
- Chuỗi OR không có ngoặc → bộ lọc mã giảm giá chỉ áp dụng cho sản phẩm Small Pet

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
