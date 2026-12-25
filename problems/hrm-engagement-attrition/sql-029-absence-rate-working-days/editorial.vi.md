## Hướng giải

1. `GENERATE_SERIES` tạo lịch tháng 6; giữ thứ Hai đến thứ Sáu.
2. Join các đợt với lịch để tách thành từng ngày.
3. `LEFT JOIN` từ bảng nhân viên giữ mẫu số đầy đủ.

## Query tham khảo

```sql
WITH cal AS (SELECT d::date AS d FROM GENERATE_SERIES(DATE '2026-06-01', DATE '2026-06-30', INTERVAL '1 day') d WHERE EXTRACT(ISODOW FROM d) < 6),
x AS (
    SELECT a.employee_id, a.absence_id, cal.d FROM absences a JOIN cal ON cal.d BETWEEN a.start_date AND a.end_date WHERE a.kind = 'sick'
)
SELECT e.department, COUNT(DISTINCT e.employee_id) AS employees, COUNT(DISTINCT x.employee_id) AS persons_absent, COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) AS absent_days,
       ROUND(COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) * 100.0 / (COUNT(DISTINCT e.employee_id) * (SELECT COUNT(*) FROM cal)), 2) AS absence_rate_pct
FROM employees e LEFT JOIN x ON x.employee_id = e.employee_id GROUP BY e.department ORDER BY e.department;
```

## Lỗi thường gặp

- tính cả thứ Bảy và Chủ nhật là vắng
- cộng cả nghỉ phép vào tỷ lệ nghỉ ốm
- ghi cả đợt vắng vào tháng 6, kể cả ngày thuộc tháng 5 và 7

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
