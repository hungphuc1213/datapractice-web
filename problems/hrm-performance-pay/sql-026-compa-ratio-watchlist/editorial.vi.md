## Hướng giải

1. Join khung lương theo cấp bậc.
2. Lọc bằng tỷ số chưa làm tròn, chỉ làm tròn khi xuất kết quả.

## Query tham khảo

```sql
SELECT e.employee_id, e.level, e.salary, ROUND(e.salary * 1.0 / r.midpoint, 2) AS compa_ratio,
       ROUND((e.salary - r.min_salary) * 100.0 / (r.max_salary - r.min_salary), 1) AS range_position_pct
FROM employees e JOIN salary_ranges r ON r.level = e.level WHERE e.salary < r.min_salary OR e.salary * 1.0 / r.midpoint < 0.9
ORDER BY compa_ratio, e.employee_id;
```

## Lỗi thường gặp

- đo vị trí từ 0 thay vì từ mức tối thiểu
- so với trung bình công ty: junior nào cũng trông bị trả thấp

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
