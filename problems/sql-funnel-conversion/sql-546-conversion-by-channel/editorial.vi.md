## Hướng giải

1. Thu gọn purchase thành mỗi người mua một dòng trước (`DISTINCT user_id`).
2. LEFT JOIN users với nó để giữ mọi người và mọi kênh.
3. `COUNT(*)` = số người, `COUNT(b.user_id)` = số người mua.

## Query tham khảo

```sql
WITH b AS (
    SELECT DISTINCT user_id FROM events WHERE event = 'purchase'
)
SELECT u.channel,
       COUNT(*)                                          AS users,
       COUNT(b.user_id)                                  AS buyers,
       ROUND(COUNT(b.user_id) * 100.0 / COUNT(*), 1)     AS conversion
FROM users u
LEFT JOIN b ON b.user_id = u.user_id
GROUP BY u.channel
ORDER BY conversion DESC, u.channel;
```

## Lỗi thường gặp

- INNER JOIN làm mất kênh không có người mua
- JOIN thẳng sự kiện purchase: người mua hai lần bị đếm hai lần
- chia cho số người có visit thay vì mọi người của kênh

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
