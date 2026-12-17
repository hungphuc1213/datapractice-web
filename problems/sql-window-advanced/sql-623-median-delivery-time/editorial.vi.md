## Hướng giải

1. `PERCENTILE_CONT(p) WITHIN GROUP (ORDER BY cột)` là hàm tổng hợp có thứ tự: dùng với GROUP BY như SUM.
2. CONT nội suy giữa hai giá trị kề nhau; DISC trả về giá trị thật đầu tiên từ mốc p trở lên.
3. Ép kết quả double precision sang numeric trước ROUND(…, 1).

## Query tham khảo

```sql
SELECT
    city,
    COUNT(*) AS deliveries,
    ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS median_minutes,
    ROUND((PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS p90_minutes,
    ROUND(AVG(minutes), 1)                                                     AS avg_minutes
FROM deliveries
GROUP BY city
ORDER BY city;
```

## Lỗi thường gặp

- PERCENTILE_DISC trả về một giá trị có sẵn thay vì nội suy
- dùng trung bình làm trung vị
- sắp minutes giảm dần nên 0.9 thành phân vị 10

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
