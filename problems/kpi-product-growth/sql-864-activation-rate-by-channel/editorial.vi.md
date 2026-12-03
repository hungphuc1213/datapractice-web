## Hướng giải

1. LEFT JOIN installs với các sự kiện hợp lệ, đặt mọi điều kiện **trong mệnh đề ON**.
2. COUNT(DISTINCT e.user_id) bỏ qua NULL của người chưa activated.

## Query tham khảo

```sql
SELECT
    i.channel,
    COUNT(DISTINCT i.user_id) AS installs,
    COUNT(DISTINCT e.user_id) AS activated,
    ROUND(COUNT(DISTINCT e.user_id) * 100.0 / COUNT(DISTINCT i.user_id), 2) AS activation_rate
FROM installs i
LEFT JOIN events e
       ON e.user_id = i.user_id
      AND e.event_name = 'first_lesson_completed'
      AND e.event_date BETWEEN i.install_date AND i.install_date + 3
GROUP BY i.channel
ORDER BY activation_rate DESC, i.channel;
```

## Lỗi thường gặp

- bỏ qua cửa sổ 3 ngày
- đếm sự kiện thay vì người dùng (người có 2 bài học bị tính 2 lần)
- đặt điều kiện sự kiện ở WHERE: người không có sự kiện biến mất khỏi installs

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
