## Hướng giải

1. JOIN bốn bảng; lọc đơn completed trong JOIN hoặc WHERE.
2. Sau khi JOIN dòng hàng, mỗi đơn lặp lại theo số dòng: đếm đơn bằng `COUNT(DISTINCT o.order_id)`.
3. GROUP BY theo id (thêm tên để hiển thị), sắp xếp, rồi `LIMIT 5`.

## Query tham khảo

```sql
SELECT
    c.customer_id,
    c.full_name,
    COUNT(DISTINCT o.order_id)          AS orders,
    ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue
FROM customers c
JOIN orders o       ON o.customer_id = c.customer_id AND o.status = 'completed'
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
GROUP BY c.customer_id, c.full_name
ORDER BY revenue DESC, c.customer_id
LIMIT 5;
```

## Lỗi thường gặp

- GROUP BY theo tên nên gộp hai khách trùng tên
- COUNT(*) đếm dòng hàng chứ không phải đơn
- sắp xếp tăng dần nên trả về 5 khách nhỏ nhất

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
