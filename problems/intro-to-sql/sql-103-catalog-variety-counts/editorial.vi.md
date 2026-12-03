## Hướng làm

1. Kết quả là một dòng gồm các con số, nên dùng hàm tổng hợp không có `GROUP BY`.
2. `COUNT(*)` đếm mọi dòng (mọi sản phẩm).
3. `COUNT(DISTINCT col)` đếm các giá trị khác nhau: dùng cho thương hiệu và thành phố sản xuất.
4. `COUNT(rating)` chỉ đếm các dòng có `rating` khác NULL, đúng bằng số sản phẩm có đánh giá.

## Câu truy vấn mẫu

```sql
SELECT
    COUNT(*)                    AS total_products,
    COUNT(DISTINCT brand)       AS brand_count,
    COUNT(DISTINCT origin_city) AS origin_city_count,
    COUNT(rating)               AS rated_products
FROM products;
```

## Lỗi thường gặp

- COUNT(*) cho rated_products → tính cả sản phẩm chưa có đánh giá
- COUNT(brand) cho brand_count → đếm số sản phẩm, không phải số thương hiệu khác nhau

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
