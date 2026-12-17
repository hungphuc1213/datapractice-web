## Hướng giải

1. Làm sạch chuỗi: `TRIM` khoảng trắng, `REPLACE(…, ',', '')` dấu phân cách.
2. `NULLIF(…, '')` đổi chuỗi rỗng thành NULL trước khi CAST (ép `''` sang numeric sẽ báo lỗi).
3. `COUNT(cột)` và `AVG(cột)` bỏ qua NULL, nên ngân sách không rõ không bị tính là 0.

## Query tham khảo

```sql
WITH b AS (
    SELECT
        COALESCE(source, 'Unknown')                             AS source,
        NULLIF(REPLACE(TRIM(budget), ',', ''), '')::numeric      AS budget_vnd
    FROM leads
)
SELECT source, COUNT(*) AS leads, COUNT(budget_vnd) AS with_budget, ROUND(AVG(budget_vnd), 0) AS avg_budget
FROM b
GROUP BY source
ORDER BY source;
```

## Lỗi thường gặp

- coi ngân sách rỗng là 0, kéo trung bình xuống
- with_budget đếm mọi lead
- để source NULL thay vì 'Unknown'

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
