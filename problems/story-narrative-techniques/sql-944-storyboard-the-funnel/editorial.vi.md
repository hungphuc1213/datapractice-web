## Hướng giải

1. Ánh xạ tên bước sang vị trí bằng CASE để sắp thứ tự phễu.
2. COUNT(DISTINCT user_id) loại các lần ghi lặp.
3. LAG theo vị trí bước cho số users của bước liền trước.

## Query tham khảo

```sql
WITH s AS (
    SELECT funnel_step,
           CASE funnel_step WHEN 'open_app' THEN 1 WHEN 'pick_movie' THEN 2 WHEN 'pick_seat' THEN 3 ELSE 4 END AS step_no,
           COUNT(DISTINCT user_id) AS users
    FROM funnel_events
    GROUP BY funnel_step
),
c AS (
    SELECT funnel_step, step_no, users, LAG(users) OVER (ORDER BY step_no) AS prev_users
    FROM s
)
SELECT funnel_step, users,
       ROUND(users * 100.0 / prev_users, 2) AS step_conversion,
       prev_users - users AS lost_users
FROM c
ORDER BY step_no;
```

## Lỗi thường gặp

- đếm sự kiện thay vì người dùng khác nhau
- so mọi bước với bước đầu thay vì bước liền trước

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
