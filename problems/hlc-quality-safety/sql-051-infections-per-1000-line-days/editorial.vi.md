## Hướng giải

1. Cộng cả hai bảng theo khoa trước khi nối.
2. Kiểm tra mẫu số nhỏ trước khi kết luận về một tỷ lệ.

## Query tham khảo

```sql
WITH d AS (SELECT ward, SUM(line_days) AS line_days FROM line_days GROUP BY ward),
i AS (SELECT ward, COUNT(*) AS n FROM infections WHERE status = 'confirmed' GROUP BY ward)
SELECT d.ward, d.line_days, COALESCE(i.n, 0) AS infections, ROUND(COALESCE(i.n, 0) * 1000.0 / d.line_days, 2) AS rate_per_1000,
       CASE WHEN d.line_days < 500 THEN 'Too few line days' WHEN COALESCE(i.n, 0) * 1000.0 / d.line_days > 2 THEN 'Above target' ELSE 'On target' END AS note
FROM d LEFT JOIN i ON i.ward = d.ward ORDER BY d.ward;
```

## Lỗi thường gặp

- nối bảng trước khi cộng nên mỗi ca bị đếm ba lần
- cộng cả ca nghi ngờ chưa được xác nhận
- làm mất khoa không có ca nhiễm khuẩn nào

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
