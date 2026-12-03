## Hướng làm

1. Lọc các sản phẩm ra mắt từ 2020: `WHERE launch_year >= 2020`.
2. Thay thành phố bị thiếu bằng chữ 'Unknown': `COALESCE(origin_city, 'Unknown') AS origin_label`.
3. Thay tồn kho bị thiếu bằng 0: `COALESCE(stock_qty, 0) AS stock_on_hand`.
4. Sắp theo nhãn đã làm sạch (có thể dùng alias trong `ORDER BY`), rồi điểm đánh giá từ cao xuống thấp với `NULLS LAST` để sản phẩm chưa đánh giá nằm cuối mỗi thành phố, rồi `product_id` để phân định khi bằng nhau.

## Câu truy vấn mẫu

```sql
SELECT
    product_id,
    product_name,
    COALESCE(origin_city, 'Unknown') AS origin_label,
    rating,
    COALESCE(stock_qty, 0)           AS stock_on_hand
FROM products
WHERE launch_year >= 2020
ORDER BY
    origin_label ASC,
    rating DESC NULLS LAST,
    product_id ASC;
```

## Lỗi thường gặp

- Sắp theo cột origin_city gốc → các dòng 'Unknown' nằm cuối thay vì đúng vị trí theo bảng chữ cái
- ORDER BY rating DESC không có NULLS LAST → sản phẩm chưa đánh giá đứng đầu mỗi thành phố
- Quên COALESCE cho stock_qty → NULL thay vì 0

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
