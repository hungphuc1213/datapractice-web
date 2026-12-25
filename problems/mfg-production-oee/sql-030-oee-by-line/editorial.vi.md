## Hướng giải

1. Sản phẩm × cycle lý tưởng = số phút thật sự cần.
2. Kiểm tra: tích của ba thành phần bằng OEE (sai lệch do làm tròn).

## Query tham khảo

```sql
SELECT line, ROUND(SUM(run_min) * 100.0 / SUM(planned_min), 1) AS availability_pct, ROUND(SUM(total_units * ideal_cycle_min) * 100.0 / SUM(run_min), 1) AS performance_pct,
       ROUND(SUM(good_units) * 100.0 / SUM(total_units), 1) AS quality_pct, ROUND(SUM(good_units * ideal_cycle_min) * 100.0 / SUM(planned_min), 1) AS oee_pct
FROM shifts GROUP BY line ORDER BY line;
```

## Lỗi thường gặp

- lấy trung bình OEE các ca: ca ngắn nặng ngang ca dài
- quên cycle time lý tưởng nên performance vô nghĩa

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
