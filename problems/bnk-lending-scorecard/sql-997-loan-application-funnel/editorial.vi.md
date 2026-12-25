## Hướng giải

1. Mỗi bước của phễu chia cho bước liền trước.
2. `COUNT(disbursed_date)` bỏ qua NULL.
3. Trừ hai ngày trong PostgreSQL cho ra số ngày.

## Query tham khảo

```sql
SELECT channel, COUNT(*) AS applications, ROUND(COUNT(*) FILTER (WHERE decision = 'approved') * 100.0 / NULLIF(COUNT(*) FILTER (WHERE decision <> 'pending'), 0), 2) AS approval_rate_pct,
       ROUND(COUNT(disbursed_date) * 100.0 / NULLIF(COUNT(*) FILTER (WHERE decision = 'approved'), 0), 2) AS take_up_rate_pct,
       ROUND(AVG(disbursed_date - applied_date), 1) AS avg_days_to_cash
FROM applications GROUP BY channel ORDER BY channel;
```

## Lỗi thường gặp

- chia cho mọi hồ sơ, gồm cả pending
- chia số giải ngân cho mọi hồ sơ

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
