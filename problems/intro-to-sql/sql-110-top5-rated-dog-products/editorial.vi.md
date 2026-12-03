## Hướng làm

1. Lọc: sản phẩm cho chó, ra mắt 2019–2023 (`BETWEEN` tính cả hai đầu), và chỉ những sản phẩm có đánh giá (`rating IS NOT NULL`).
2. Sắp xếp: điểm đánh giá từ cao xuống thấp, rồi sản phẩm rẻ hơn trước (`price ASC`), rồi `product_id` để thứ tự luôn cố định.
3. Giữ năm dòng đầu bằng `LIMIT 5`.
4. Việc loại sản phẩm chưa đánh giá rất quan trọng: trong PostgreSQL NULL đứng đầu khi sắp `DESC` và sẽ chiếm các vị trí top.

## Câu truy vấn mẫu

```sql
SELECT
    product_id,
    product_name,
    launch_year,
    rating,
    price
FROM products
WHERE pet_type = 'Dog'
  AND launch_year BETWEEN 2019 AND 2023
  AND rating IS NOT NULL
ORDER BY
    rating DESC,
    price ASC,
    product_id ASC
LIMIT 5;
```

## Lỗi thường gặp

- Dùng > 2019 AND < 2023 → mất sản phẩm năm 2019 và 2023
- Không lọc NULL → sản phẩm chưa đánh giá đứng đầu khi sắp DESC
- Phân định bằng price DESC → sai sản phẩm thắng khi bằng điểm

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
