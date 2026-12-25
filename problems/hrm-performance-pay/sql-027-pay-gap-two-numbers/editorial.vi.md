## Hướng giải

1. `GROUPING SETS ((level), ())` thêm dòng tổng được tính từ dữ liệu gốc.
2. `FILTER` tách nữ và nam.
3. `GROUPING(level)` bằng 1 ở dòng tổng: dùng để sắp xếp.

## Query tham khảo

```sql
SELECT COALESCE(level, 'All levels') AS level, COUNT(*) FILTER (WHERE gender = 'F') AS women, COUNT(*) FILTER (WHERE gender = 'M') AS men,
       ROUND(AVG(salary) FILTER (WHERE gender = 'F'), 0) AS avg_women, ROUND(AVG(salary) FILTER (WHERE gender = 'M'), 0) AS avg_men,
       ROUND((AVG(salary) FILTER (WHERE gender = 'M') - AVG(salary) FILTER (WHERE gender = 'F')) * 100.0 / AVG(salary) FILTER (WHERE gender = 'M'), 1) AS gap_pct
FROM employees GROUP BY GROUPING SETS ((level), ()) ORDER BY GROUPING(level), level;
```

## Lỗi thường gặp

- chia cho trung bình của nữ
- lấy trung bình các cấp bậc ở dòng cuối nên che mất việc ai giữ vị trí senior

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
