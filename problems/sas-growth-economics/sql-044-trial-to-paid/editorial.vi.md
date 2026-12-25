## Hướng giải

1. Trong PostgreSQL, ngày cộng 14 là ngày của hai tuần sau.
2. `COUNT(converted_on)` bỏ qua các giá trị NULL.

## Query tham khảo

```sql
SELECT source, COUNT(*) AS finished_trials, COUNT(converted_on) AS converted, ROUND(COUNT(converted_on) * 100.0 / COUNT(*), 1) AS conversion_pct,
       ROUND(AVG(converted_on - started_on), 1) AS avg_days_to_convert
FROM trials WHERE started_on + 14 <= DATE '2026-06-30' GROUP BY source ORDER BY conversion_pct DESC, source;
```

## Lỗi thường gặp

- tính cả lượt dùng thử còn hạn
- chia cho mọi lượt dùng thử thay vì của từng nguồn

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
