## Hướng giải

1. Tổng hợp doanh thu theo quý và thành phố trước.
2. `DENSE_RANK() OVER (PARTITION BY quý ORDER BY revenue DESC)` xếp hạng lại từ đầu mỗi quý.
3. Lọc theo hạng ở query ngoài: không dùng được window function trong WHERE của cùng SELECT.

## Query tham khảo

```sql
WITH q AS (
    SELECT DATE_TRUNC('quarter', o.order_date)::date AS quarter_start, c.city, SUM(o.amount) AS revenue
    FROM orders o
    JOIN customers c ON c.customer_id = o.customer_id
    WHERE o.status = 'delivered'
    GROUP BY 1, 2
), r AS (
    SELECT *, DENSE_RANK() OVER (PARTITION BY quarter_start ORDER BY revenue DESC) AS city_rank
    FROM q
)
SELECT quarter_start, city, revenue, city_rank
FROM r
WHERE city_rank <= 2
ORDER BY quarter_start, city_rank, city;
```

## Lỗi thường gặp

- xếp hạng trên mọi quý thay vì trong từng quý
- xếp doanh thu nhỏ nhất lên đầu
- một LIMIT 2 chỉ giữ hai dòng cho cả kết quả, không phải mỗi quý

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
