## Hướng giải

1. `LAG(opened_at)` theo người chơi cho lượt mở trước; hiệu là một INTERVAL.
2. Gắn cờ 1 khi không có lượt mở trước (NULL) hoặc khoảng cách hơn 30 phút; CASE có điều kiện NULL sẽ rơi vào ELSE.
3. Số phiên là tổng các cờ.

## Query tham khảo

```sql
WITH f AS (
    SELECT player_id, opened_at,
           CASE WHEN opened_at - LAG(opened_at) OVER (PARTITION BY player_id ORDER BY opened_at) <= INTERVAL '30 minutes'
                THEN 0 ELSE 1 END AS new_session
    FROM app_opens
)
SELECT player_id,
       SUM(new_session)                                  AS sessions,
       COUNT(*)                                          AS opens,
       ROUND(COUNT(*)::numeric / SUM(new_session), 2)    AS avg_opens_per_session
FROM f
GROUP BY player_id
ORDER BY player_id;
```

## Lỗi thường gặp

- `< 30 phút`: khoảng đúng 30 phút bị tách phiên mới
- LAG không có PARTITION BY so với lượt mở của người khác
- lượt mở đầu tiên (LAG là NULL) không được tính là bắt đầu phiên

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
