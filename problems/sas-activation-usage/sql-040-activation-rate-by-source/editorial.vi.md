## Hướng giải

1. Lọc người dùng trước, rồi mới nối sự kiện.
2. `COUNT(DISTINCT event)` kèm điều kiện sẽ ra 2 khi đủ cả hai bước.
3. Dùng `LEFT JOIN` để giữ lại người dùng im lặng.

## Query tham khảo

```sql
WITH mature AS (SELECT * FROM users WHERE signed_up_at < TIMESTAMP '2026-06-24 00:00:00'),
a AS (
    SELECT u.user_id, u.source,
           COUNT(DISTINCT e.event) FILTER (WHERE e.event IN ('create_project', 'invite_teammate') AND e.event_at < u.signed_up_at + INTERVAL '7 days') AS steps
    FROM mature u LEFT JOIN events e ON e.user_id = u.user_id GROUP BY u.user_id, u.source
)
SELECT source, COUNT(*) AS signups, COUNT(*) FILTER (WHERE steps = 2) AS activated, ROUND(COUNT(*) FILTER (WHERE steps = 2) * 100.0 / COUNT(*), 1) AS activation_pct
FROM a GROUP BY source ORDER BY source;
```

## Lỗi thường gặp

- chấp nhận sự kiện ở bất kỳ thời điểm nào: người dùng cũ mỗi tuần lại đẹp hơn
- tính cả người mới đăng ký hôm qua, chưa kịp dùng
- làm mất những người chưa từng làm gì

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
