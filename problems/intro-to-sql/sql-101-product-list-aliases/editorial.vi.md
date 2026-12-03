## Hướng làm

1. Đọc yêu cầu kết quả: bốn cột, trong đó ba cột được đổi tên.
2. Liệt kê các cột trong `SELECT` đúng thứ tự của bảng Kết quả.
3. Đổi tên cột bằng `AS new_name`: `product_name AS item_name`, `price AS unit_price_usd`, `weight_g AS pack_weight_g`.
4. Không cần lọc, nên không có `WHERE`: mọi sản phẩm đều được trả về.

## Câu truy vấn mẫu

```sql
SELECT
    product_id,
    product_name AS item_name,
    price        AS unit_price_usd,
    weight_g     AS pack_weight_g
FROM products;
```

## Lỗi thường gặp

- Đặt stock_qty vào pack_weight_g thay vì weight_g
- Chọn đúng cột nhưng quên alias → sai tên cột
- SELECT * → trả về mọi cột thay vì bốn cột được yêu cầu

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
