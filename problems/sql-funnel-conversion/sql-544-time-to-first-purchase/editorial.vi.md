## Hướng giải

1. Mỗi người một dòng với visit đầu tiên và lần mua đầu tiên (`MIN … FILTER`).
2. EPOCH đổi cả khoảng thời gian ra giây; / 3600 ra giờ.
3. Trung vị theo kênh bằng PERCENTILE_CONT.

## Query tham khảo

```sql
WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')    AS first_visit,
           MIN(event_time) FILTER (WHERE event = 'purchase') AS first_purchase
    FROM events
    GROUP BY user_id
)
SELECT u.channel,
       COUNT(*) AS buyers,
       ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (
           ORDER BY EXTRACT(EPOCH FROM f.first_purchase - f.first_visit) / 3600))::numeric, 1) AS median_hours
FROM f
JOIN users u ON u.user_id = f.user_id
WHERE f.first_purchase IS NOT NULL
GROUP BY u.channel
ORDER BY u.channel;
```

## Lỗi thường gặp

- tính từ lượt visit cuối cùng
- lấy trung bình thay vì trung vị
- EXTRACT(HOUR FROM interval) bỏ mất phần ngày của khoảng thời gian

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
