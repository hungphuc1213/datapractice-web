## Hướng giải

1. Xác định các đợt nằm viện gốc ở bước đầu.
2. `EXISTS` chỉ trả lời có hoặc không, nên hai lần quay lại không bị đếm hai lần.
3. `discharged_on + 30` là ngày cuối cùng được tính.

## Query tham khảo

```sql
WITH idx AS (SELECT * FROM stays WHERE discharged_on BETWEEN DATE '2026-01-01' AND DATE '2026-05-31' AND died = 'no'),
r AS (
    SELECT i.stay_id, i.department, EXISTS (
        SELECT 1 FROM stays s WHERE s.patient_id = i.patient_id AND s.planned = 'no' AND s.admitted_on > i.discharged_on AND s.admitted_on <= i.discharged_on + 30
    ) AS back
    FROM idx i
)
SELECT department, COUNT(*) AS discharges, COUNT(*) FILTER (WHERE back) AS readmitted, ROUND(COUNT(*) FILTER (WHERE back) * 100.0 / COUNT(*), 1) AS readmission_pct
FROM r GROUP BY department ORDER BY department;
```

## Lỗi thường gặp

- coi điều trị tiếp theo đã hẹn trước là thất bại
- chỉ tìm ca quay lại đúng khoa cũ
- tính cả ca xuất viện trong tháng 6, khi chưa đủ 30 ngày

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
