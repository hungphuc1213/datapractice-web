## Hướng giải

1. GROUP BY theo ngày.
2. Tử số và mẫu số phải cùng đơn vị: phiên / phiên, người dùng / người dùng.
3. `COUNT(DISTINCT user_id) FILTER (WHERE purchased)` đếm số người mua không trùng.

## Query tham khảo

```sql
SELECT
    session_date,
    COUNT(*) AS sessions,
    COUNT(DISTINCT user_id) AS users,
    ROUND(COUNT(*) FILTER (WHERE purchased) * 100.0 / COUNT(*), 2) AS session_cr,
    ROUND(COUNT(DISTINCT user_id) FILTER (WHERE purchased) * 100.0 / COUNT(DISTINCT user_id), 2) AS user_cr
FROM app_sessions
GROUP BY session_date
ORDER BY session_date;
```

## Lỗi thường gặp

- user_cr đếm số phiên mua, không phải số người mua
- user_cr chia số người mua cho số phiên

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
