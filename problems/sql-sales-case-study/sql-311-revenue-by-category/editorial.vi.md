## Hướng giải

1. Bắt đầu từ `order_items` (mỗi dòng hàng một dòng), JOIN `orders` để lấy status và `products` để lấy giá và danh mục.
2. Tính doanh thu dòng với `100.0` để giữ phần thập phân, rồi SUM theo danh mục.

## Query tham khảo

```sql
SELECT
    p.category,
    SUM(oi.quantity)                    AS units,
    ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue
FROM order_items oi
JOIN orders o   ON o.order_id = oi.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'completed'
GROUP BY p.category
ORDER BY revenue DESC, p.category;
```

## Lỗi thường gặp

- bỏ qua giảm giá của dòng hàng
- giữ dòng hàng của đơn bị hủy
- (100 - discount_pct) / 100 là chia số nguyên (ra 0)

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
