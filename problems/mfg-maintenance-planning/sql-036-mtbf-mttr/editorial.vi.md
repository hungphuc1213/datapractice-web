## Hướng giải

1. Đặt điều kiện `kind` vào phần `ON`.
2. Phút / 60 = giờ.
3. `NULLIF` bảo vệ máy không hỏng lần nào.

## Query tham khảo

```sql
SELECT m.machine, COUNT(j.job_id) AS failures, ROUND(m.run_hours * 1.0 / NULLIF(COUNT(j.job_id), 0), 1) AS mtbf_hours, ROUND(AVG(j.minutes) / 60.0, 2) AS mttr_hours,
       ROUND(m.run_hours * 100.0 / (m.run_hours + COALESCE(SUM(j.minutes), 0) / 60.0), 1) AS availability_pct
FROM machines m LEFT JOIN maintenance j ON j.machine = m.machine AND j.kind = 'failure' GROUP BY m.machine, m.run_hours ORDER BY m.machine;
```

## Lỗi thường gặp

- tính cả bảo trì kế hoạch: máy được chăm kỹ trông kém tin cậy
- lọc trong WHERE nên máy không hỏng bị biến mất

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
