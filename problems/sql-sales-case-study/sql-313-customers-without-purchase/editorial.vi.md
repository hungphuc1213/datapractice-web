## Hướng giải

1. Điều kiện là về đơn hoàn thành: `NOT EXISTS (đơn completed của khách này)` (hoặc anti-join).
2. Để đếm đơn hủy, LEFT JOIN với điều kiện status **trong mệnh đề ON** để giữ khách chưa có đơn.
3. `COUNT(o.order_id)` cho 0 với họ; `COUNT(*)` sẽ cho 1.

## Query tham khảo

```sql
SELECT
    c.customer_id,
    c.full_name,
    c.city,
    COUNT(o.order_id) AS cancelled_orders
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'cancelled'
WHERE NOT EXISTS (
    SELECT 1 FROM orders x WHERE x.customer_id = c.customer_id AND x.status = 'completed'
)
GROUP BY c.customer_id, c.full_name, c.city
ORDER BY c.customer_id;
```

## Lỗi thường gặp

- chỉ giữ khách chưa từng đặt đơn (bỏ sót khách chỉ có đơn hủy)
- liệt kê mọi khách có đơn hủy, kể cả khi họ cũng có đơn hoàn thành
- COUNT(*) ra 1 cho khách không có đơn nào

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
