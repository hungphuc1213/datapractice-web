## Hướng giải

1. `signup_date + 7` là một DATE (0 giờ ngày thứ 8); so TIMESTAMP với `<` giữ trọn ngày thứ 7.
2. Tạo tập người đã chuyển đổi trước (DISTINCT), rồi LEFT JOIN mọi người dùng với tập đó.
3. `DATE_TRUNC('week', …)` trả về Thứ Hai của tuần.

## Query tham khảo

```sql
WITH conv AS (
    SELECT DISTINCT u.user_id
    FROM users u
    JOIN events e ON e.user_id = u.user_id
                 AND e.event = 'purchase'
                 AND e.event_time < u.signup_date + 7
)
SELECT DATE_TRUNC('week', u.signup_date)::date              AS signup_week,
       COUNT(*)                                             AS signups,
       COUNT(c.user_id)                                     AS converted,
       ROUND(COUNT(c.user_id) * 100.0 / COUNT(*), 1)        AS conversion_7d
FROM users u
LEFT JOIN conv c ON c.user_id = u.user_id
GROUP BY 1
ORDER BY 1;
```

## Lỗi thường gặp

- `<= signup_date + 7` tính cả lần mua của ngày thứ 8
- tính mọi lần mua, bất kể lúc nào
- chia cohort theo tháng thay vì theo tuần

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
