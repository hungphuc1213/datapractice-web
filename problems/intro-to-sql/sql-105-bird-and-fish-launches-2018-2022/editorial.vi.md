## Hướng làm

1. Khoảng năm tính cả hai đầu: `launch_year BETWEEN 2018 AND 2022`.
2. Loại thú cưng là Bird **hoặc** Fish: `(pet_type = 'Bird' OR pet_type = 'Fish')` (hoặc `pet_type IN ('Bird', 'Fish')`).
3. Đặt OR trong dấu ngoặc. `AND` được tính trước `OR`, nên nếu không có ngoặc mọi sản phẩm Fish ở bất kỳ năm nào cũng lọt vào.

## Câu truy vấn mẫu

```sql
SELECT
    product_id,
    product_name,
    pet_type,
    launch_year
FROM products
WHERE launch_year BETWEEN 2018 AND 2022
  AND (pet_type = 'Bird' OR pet_type = 'Fish');
```

## Lỗi thường gặp

- Dùng > 2018 AND < 2022 → mất sản phẩm đúng năm 2018 hoặc 2022
- Không có ngoặc quanh OR → sản phẩm Fish ở mọi năm lọt vào

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
