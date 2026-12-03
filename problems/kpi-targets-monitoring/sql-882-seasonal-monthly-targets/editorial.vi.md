## Hướng giải

1. `SUM(revenue) OVER ()` đưa tổng năm 2025 lên mọi dòng.
2. CROSS JOIN với bảng target một dòng.
3. Chỉ làm tròn ở bước cuối.

## Query tham khảo

```sql
SELECT
    (s.month + INTERVAL '1 year')::date AS month_2026,
    ROUND(s.revenue * 100.0 / SUM(s.revenue) OVER (), 2) AS share_pct,
    ROUND(a.target * s.revenue::numeric / SUM(s.revenue) OVER (), 0) AS target
FROM sales_2025 s
CROSS JOIN annual_target a
ORDER BY month_2026;
```

## Lỗi thường gặp

- chia đều target (÷ 12)
- nhân với tỷ trọng đã làm tròn (tổng target không còn khớp cả năm)

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
