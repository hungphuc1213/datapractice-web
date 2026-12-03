## Hướng giải

1. Gắn cờ day 1, 7 và 30 cho từng người bằng BOOL_OR.
2. LEFT JOIN giữ người không bao giờ quay lại (cờ là NULL, không được đếm).
3. Gom theo tháng đăng ký.

## Query tham khảo

```sql
WITH f AS (
    SELECT s.user_id, DATE_TRUNC('month', s.signup_date)::date AS cohort_month,
           BOOL_OR(a.active_date = s.signup_date + 1) AS r1,
           BOOL_OR(a.active_date = s.signup_date + 7) AS r7,
           BOOL_OR(a.active_date = s.signup_date + 30) AS r30
    FROM signups s
    LEFT JOIN activity a ON a.user_id = s.user_id
    GROUP BY s.user_id, s.signup_date
)
SELECT cohort_month, COUNT(*) AS users,
       ROUND(COUNT(*) FILTER (WHERE r1) * 100.0 / COUNT(*), 2) AS d1,
       ROUND(COUNT(*) FILTER (WHERE r7) * 100.0 / COUNT(*), 2) AS d7,
       ROUND(COUNT(*) FILTER (WHERE r30) * 100.0 / COUNT(*), 2) AS d30
FROM f
GROUP BY cohort_month
ORDER BY cohort_month;
```

## Lỗi thường gặp

- d30 tính mọi hoạt động trong vòng 30 ngày
- cohort theo tháng hoạt động thay vì tháng đăng ký

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
