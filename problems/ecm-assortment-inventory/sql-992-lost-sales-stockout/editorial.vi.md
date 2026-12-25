## Hướng giải

1. `AVG(…) FILTER (WHERE in_stock = 1)` tách hai loại số 0.
2. Trung bình trên không dòng nào là NULL: cứ để nó đi qua công thức.
3. Join giá sau cùng và chỉ làm tròn một lần.

## Query tham khảo

```sql
WITH d AS (SELECT sku, COUNT(*) FILTER (WHERE in_stock = 0) AS days_out, AVG(units_sold) FILTER (WHERE in_stock = 1) AS avg_demand FROM daily_stock GROUP BY sku)
SELECT d.sku, d.days_out, ROUND(d.avg_demand, 2) AS avg_daily_demand, ROUND(d.avg_demand * d.days_out, 1) AS lost_units,
       ROUND(d.avg_demand * d.days_out * p.price, 0) AS lost_revenue
FROM d JOIN products p ON p.sku = d.sku WHERE d.days_out > 0 ORDER BY lost_revenue DESC NULLS LAST, d.sku;
```

## Lỗi thường gặp

- tính cả ngày hết hàng vào trung bình nên che mất vấn đề
- bỏ những ngày còn hàng nhưng không bán được
- ghi 0 cho sản phẩm chưa từng có hàng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
