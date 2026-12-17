## Hướng giải

1. `generate_series(đầu, cuối, INTERVAL '1 day')` tạo mỗi ngày một dòng (date spine).
2. LEFT JOIN events với mọi điều kiện **trong ON**, khớp khoảng nửa mở `[day, day + 1)`.
3. Đếm một cột của bảng events để ngày trống ra 0.

## Query tham khảo

```sql
WITH cal AS (
    SELECT generate_series(DATE '2026-03-01', DATE '2026-03-14', INTERVAL '1 day')::date AS day
)
SELECT c.day,
       COUNT(e.user_id)          AS purchases,
       COUNT(DISTINCT e.user_id) AS buyers
FROM cal c
LEFT JOIN events e
       ON e.event = 'purchase'
      AND e.event_time >= c.day
      AND e.event_time <  c.day + 1
GROUP BY c.day
ORDER BY c.day;
```

## Lỗi thường gặp

- chỉ GROUP BY events: ngày không có đơn mua biến mất
- đặt `event = 'purchase'` ở WHERE, biến LEFT JOIN thành INNER JOIN
- COUNT(*) ra 1 vào ngày trống

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
