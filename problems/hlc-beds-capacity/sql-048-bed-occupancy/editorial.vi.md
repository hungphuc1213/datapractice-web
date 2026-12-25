## Hướng giải

1. Trước hết tìm các đợt nằm viện có giao với tháng 6.
2. Sau đó cắt hai đầu: `GREATEST` cho ngày bắt đầu, `LEAST` cho ngày kết thúc.
3. Ngày sau đêm cuối cùng là 1/7, nên hiệu hai ngày chính là số đêm.

## Query tham khảo

```sql
WITH d AS (
    SELECT ward, LEAST(COALESCE(discharged_on, DATE '2026-07-01'), DATE '2026-07-01') - GREATEST(admitted_on, DATE '2026-06-01') AS days
    FROM stays WHERE admitted_on < DATE '2026-07-01' AND (discharged_on IS NULL OR discharged_on > DATE '2026-06-01')
)
SELECT w.ward, w.beds, SUM(d.days) AS patient_days, ROUND(SUM(d.days) / 30.0, 1) AS avg_census, ROUND(SUM(d.days) * 100.0 / (w.beds * 30), 1) AS occupancy_pct
FROM wards w JOIN d ON d.ward = w.ward GROUP BY w.ward, w.beds ORDER BY occupancy_pct DESC, w.ward;
```

## Lỗi thường gặp

- chỉ xét bệnh nhân nhập viện trong tháng 6
- cộng cả những đêm của tháng 5 vào tháng 6
- bỏ quên bệnh nhân còn đang nằm viện

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
