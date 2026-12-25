## Hướng giải

1. Hai điều kiện: đã vào làm và chưa nghỉ.
2. Bắt buộc có ngoặc quanh phần `OR`.

## Query tham khảo

```sql
SELECT department, COUNT(*) AS headcount, ROUND(SUM(workload_pct) / 100.0, 2) AS fte
FROM employees WHERE hire_date <= DATE '2025-12-31' AND (leave_date IS NULL OR leave_date > DATE '2025-12-31')
GROUP BY department ORDER BY department;
```

## Lỗi thường gặp

- dùng leave_date IS NULL: người nghỉ sau đó bị biến mất
- đếm cả người vào làm sau đó
- đếm cả người có ngày nghỉ đầu tiên là 31/12

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
