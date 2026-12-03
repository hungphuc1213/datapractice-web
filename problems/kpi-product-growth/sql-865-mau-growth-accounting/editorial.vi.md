## Hướng giải

1. Với mỗi cặp người dùng-tháng, LAG cho tháng hoạt động trước đó và MIN(...) OVER cho tháng đầu tiên.
2. Phân loại bằng FILTER: tháng đầu → new; tháng hoạt động trước = tháng liền trước → retained; còn lại → resurrected.
3. Churned: người dùng tháng trước không có dòng tháng này (anti-join bằng LEFT JOIN … IS NULL).

## Query tham khảo

```sql
WITH a AS (
    SELECT user_id, month,
           LAG(month) OVER (PARTITION BY user_id ORDER BY month) AS prev_active,
           MIN(month) OVER (PARTITION BY user_id) AS first_month
    FROM monthly_active
),
months AS (SELECT DISTINCT month FROM monthly_active),
status AS (
    SELECT month,
           COUNT(*) AS mau,
           COUNT(*) FILTER (WHERE month = first_month) AS new_users,
           COUNT(*) FILTER (WHERE prev_active = (month - INTERVAL '1 month')::date) AS retained,
           COUNT(*) FILTER (WHERE month > first_month AND prev_active < (month - INTERVAL '1 month')::date) AS resurrected
    FROM a
    GROUP BY month
),
churn AS (
    SELECT m.month, COUNT(p.user_id) AS churned
    FROM months m
    LEFT JOIN monthly_active p ON p.month = (m.month - INTERVAL '1 month')::date
    LEFT JOIN monthly_active c ON c.user_id = p.user_id AND c.month = m.month
    WHERE c.user_id IS NULL
    GROUP BY m.month
)
SELECT s.month, s.mau, s.new_users, s.retained, s.resurrected, COALESCE(c.churned, 0) AS churned
FROM status s
LEFT JOIN churn c USING (month)
WHERE s.month > (SELECT MIN(month) FROM monthly_active)
ORDER BY s.month;
```

## Lỗi thường gặp

- người quay lại sau thời gian vắng bị tính là người mới
- retained = từng hoạt động ở bất kỳ tháng nào trước đó (không có resurrected)

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
