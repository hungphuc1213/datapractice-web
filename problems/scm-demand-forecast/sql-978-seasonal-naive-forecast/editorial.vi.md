## Hướng giải

1. Join bảng với chính nó: cùng `sku`, tháng trừ đi một năm.
2. `LAG(units, 12)` sẽ sai ở đây vì có tháng bị thiếu.
3. Đặt `ABS` bên trong `SUM`.

## Query tham khảo

```sql
WITH f AS (SELECT a.sku, a.month, a.units AS actual, b.units AS forecast FROM monthly_sales a  JOIN monthly_sales b
             ON b.sku = a.sku AND b.month = (a.month - INTERVAL '1 year')::date WHERE a.month >= DATE '2026-01-01')
SELECT sku, COUNT(*) AS months_compared, SUM(actual) AS actual_units, SUM(COALESCE(forecast, 0)) AS forecast_units,
       ROUND(SUM(ABS(COALESCE(forecast, 0) - actual)) * 100.0 / SUM(actual), 2) AS wape_pct
FROM f GROUP BY sku ORDER BY sku;
```

## Lỗi thường gặp

- coi tháng thiếu dữ liệu là dự báo bằng 0
- dùng tháng liền trước thay cho cùng tháng năm trước

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
