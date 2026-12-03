## Hướng giải

1. UNION ALL các dòng thiết bị với một dòng tổng mỗi tuần.
2. Tính mọi tỷ lệ từ số phiên và số đơn của chính nó.
3. Window SUM … FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week) cho tổng phiên của tuần để tính tỷ trọng.

## Query tham khảo

```sql
WITH combined AS (
    SELECT week, device, sessions, orders FROM weekly_traffic
    UNION ALL
    SELECT week, 'ALL', SUM(sessions), SUM(orders) FROM weekly_traffic GROUP BY week
)
SELECT week, device, sessions, orders,
       ROUND(orders * 100.0 / sessions, 2) AS conversion_rate,
       ROUND(sessions * 100.0 / SUM(sessions) FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week), 2) AS session_share
FROM combined
ORDER BY week, device;
```

## Lỗi thường gặp

- tỷ lệ 'ALL' = trung bình tỷ lệ các thiết bị (che mất mix effect)

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
