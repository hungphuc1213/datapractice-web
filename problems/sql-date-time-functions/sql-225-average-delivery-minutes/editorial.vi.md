## Hướng giải

1. `delivered_at - ordered_at` là một INTERVAL.
2. `EXTRACT(EPOCH FROM interval)` đổi cả khoảng thời gian ra giây; chia 60.
3. Tính trung bình và giá trị lớn nhất theo cửa hàng, làm tròn ở bước cuối.

## Query tham khảo

```sql
SELECT
    store,
    COUNT(*) AS deliveries,
    ROUND(AVG(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60), 1) AS avg_minutes,
    ROUND(MAX(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60), 1) AS max_minutes
FROM orders
WHERE channel = 'delivery' AND delivered_at IS NOT NULL
GROUP BY store
ORDER BY store;
```

## Lỗi thường gặp

- EXTRACT(MINUTE FROM interval) chỉ đọc phần phút: 1 giờ 05 phút ra 5
- quên chia số giây epoch cho 60
- cắt mỗi lần giao về số phút nguyên trước khi tính trung bình

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
