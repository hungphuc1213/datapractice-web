## Hướng giải

1. Gom đơn hoàn thành theo ngày trong một CTE.
2. LEFT JOIN bảng traffic với CTE để giữ mọi ngày.
3. COALESCE số đếm thiếu thành 0; để AOV là NULL khi không có đơn (chia cho NULL ra NULL).
4. Nhân với 100.0 (không phải 100) để phép chia không thành chia số nguyên.

## Query tham khảo

```sql
WITH done AS (
    SELECT order_date, COUNT(*) AS orders, SUM(amount) AS gmv
    FROM orders
    WHERE status = 'completed'
    GROUP BY order_date
)
SELECT
    t.day,
    t.sessions,
    COALESCE(d.orders, 0) AS orders,
    COALESCE(d.gmv, 0) AS gmv,
    ROUND(d.gmv::numeric / d.orders, 0) AS aov,
    ROUND(COALESCE(d.orders, 0) * 100.0 / t.sessions, 2) AS conversion_rate
FROM daily_traffic t
LEFT JOIN done d ON d.order_date = t.day
ORDER BY t.day;
```

## Lỗi thường gặp

- tính cả đơn bị hủy và bị trả
- INNER JOIN làm mất ngày không có đơn
- AOV chia GMV cho số phiên

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
