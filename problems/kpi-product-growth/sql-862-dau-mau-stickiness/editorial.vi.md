## Hướng giải

1. Người dùng không trùng theo ngày ở một CTE, theo tháng ở CTE khác.
2. Lấy trung bình giá trị ngày theo tháng và ghép với MAU.

## Query tham khảo

```sql
WITH daily AS (
    SELECT DATE_TRUNC('month', event_date)::date AS month, event_date, COUNT(DISTINCT user_id) AS dau
    FROM events
    GROUP BY 1, 2
),
monthly AS (
    SELECT DATE_TRUNC('month', event_date)::date AS month, COUNT(DISTINCT user_id) AS mau
    FROM events
    GROUP BY 1
)
SELECT d.month, ROUND(AVG(d.dau), 2) AS avg_dau, m.mau, ROUND(AVG(d.dau) * 100 / m.mau, 2) AS stickiness
FROM daily d
JOIN monthly m USING (month)
GROUP BY d.month, m.mau
ORDER BY d.month;
```

## Lỗi thường gặp

- DAU đếm sự kiện, không phải người dùng không trùng
- MAU cộng dồn người dùng từng ngày (người hoạt động 5 ngày bị tính 5 lần)

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
