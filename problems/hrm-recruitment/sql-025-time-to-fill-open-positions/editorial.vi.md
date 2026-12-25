## Hướng giải

1. `PERCENTILE_CONT(0.5)` bỏ qua NULL.
2. `COUNT(accepted_on)` đếm vị trí đã lấp.
3. `FILTER` giới hạn phép lấy max cho vị trí còn trống.

## Query tham khảo

```sql
SELECT department, COUNT(accepted_on) AS filled, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY accepted_on - opened_on)::numeric, 1) AS median_days_to_fill,
       COUNT(*) - COUNT(accepted_on) AS still_open, MAX(DATE '2026-06-30' - opened_on) FILTER (WHERE accepted_on IS NULL) AS oldest_open_days
FROM positions GROUP BY department ORDER BY department;
```

## Lỗi thường gặp

- dùng trung bình: một vị trí 170 ngày quyết định tất cả
- coi vị trí còn trống như đã lấp vào ngày 30/6

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
