## Hướng giải

1. `GROUP BY ROLLUP (city)` thêm một dòng tổng tính trên **mọi đơn**, không phải trên kết quả của các thành phố.
2. Tỉ lệ theo trạng thái bằng `COUNT(*) FILTER (WHERE status = …)`.
3. Ghi nhãn dòng tổng bằng GROUPING() và đặt nó ở cuối.

## Query tham khảo

```sql
SELECT
    CASE WHEN GROUPING(c.city) = 1 THEN 'All cities' ELSE c.city END                          AS city,
    COUNT(*)                                                                                  AS orders,
    ROUND(COUNT(*) FILTER (WHERE o.status = 'delivered') * 100.0 / COUNT(*), 1)               AS delivered_pct,
    ROUND(COUNT(*) FILTER (WHERE o.status = 'cancelled') * 100.0 / COUNT(*), 1)               AS cancelled_pct,
    ROUND(COUNT(*) FILTER (WHERE o.status = 'returned')  * 100.0 / COUNT(*), 1)               AS returned_pct,
    COALESCE(SUM(o.amount) FILTER (WHERE o.status IN ('cancelled', 'returned')), 0)           AS lost_revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY ROLLUP (c.city)
ORDER BY GROUPING(c.city), c.city;
```

## Lỗi thường gặp

- không có ROLLUP: thiếu dòng tổng
- dòng tổng lấy trung bình tỉ lệ của các thành phố
- doanh thu mất chỉ tính đơn bị hủy

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
