## Hướng giải

1. Mỗi người dùng một dòng với hai cờ boolean (BOOL_OR trên hoạt động của người đó).
2. `date + 7` cộng ngày vào DATE trong PostgreSQL.
3. Rồi tổng hợp các cờ theo ngày cài.

## Query tham khảo

```sql
WITH flags AS (
    SELECT
        i.user_id,
        i.install_date,
        BOOL_OR(a.active_date = i.install_date + 7) AS exact7,
        BOOL_OR(a.active_date BETWEEN i.install_date + 1 AND i.install_date + 7) AS within7
    FROM installs i
    LEFT JOIN activity a ON a.user_id = i.user_id
    GROUP BY i.user_id, i.install_date
)
SELECT
    install_date,
    COUNT(*) AS installs,
    ROUND(COUNT(*) FILTER (WHERE exact7) * 100.0 / COUNT(*), 2) AS d7_exact,
    ROUND(COUNT(*) FILTER (WHERE within7) * 100.0 / COUNT(*), 2) AS d7_within
FROM flags
GROUP BY install_date
ORDER BY install_date;
```

## Lỗi thường gặp

- `within` tính từ ngày 0 nên ai cũng được tính là quay lại
- `exact` dùng ngày 7 trở về sau

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
