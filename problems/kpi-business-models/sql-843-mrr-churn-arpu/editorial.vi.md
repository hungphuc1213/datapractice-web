## Hướng giải

1. Ghép mỗi tháng với các thuê bao còn hiệu lực vào ngày đầu tháng (LEFT JOIN với điều kiện khoảng ngày).
2. `end_date IS NULL OR end_date > month_start` giữ lại thuê bao vẫn đang dùng.
3. Đếm churn bằng `COUNT(*) FILTER (WHERE end_date < month_start + INTERVAL '1 month')`.
4. Chia với NULLIF(…, 0) để tránh chia cho 0.

## Query tham khảo

```sql
SELECT
    m.month_start,
    COUNT(s.sub_id) AS active_subs,
    COALESCE(SUM(s.monthly_price), 0) AS mrr,
    COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') AS churned,
    ROUND(COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') * 100.0 / NULLIF(COUNT(s.sub_id), 0), 2) AS churn_rate,
    ROUND(SUM(s.monthly_price)::numeric / NULLIF(COUNT(s.sub_id), 0), 0) AS arpu
FROM months m
LEFT JOIN subscriptions s
       ON s.start_date <= m.month_start
      AND (s.end_date IS NULL OR s.end_date > m.month_start)
GROUP BY m.month_start
ORDER BY m.month_start;
```

## Lỗi thường gặp

- `end_date > month_start` thiếu `IS NULL`: thuê bao còn đang dùng bị mất
- coi ngày hủy vẫn còn hiệu lực (`end_date >= month_start`)
- mẫu số churn tính cả thuê bao bắt đầu trong tháng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
