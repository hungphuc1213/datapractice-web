## Hướng giải

1. Gộp bảng mua hàng và sản lượng trước khi join.
2. Kiểm tra: price variance + usage variance = chi phí thực tế − chi phí chuẩn.

## Query tham khảo

```sql
WITH u AS (SELECT SUM(units) AS units FROM production),
a AS (SELECT material, SUM(kg) AS kg, SUM(kg * price_per_kg) AS cost FROM purchases GROUP BY material)
SELECT s.material, a.cost AS actual_cost, ROUND(u.units * s.kg_per_unit * s.std_price, 0) AS standard_cost,
       ROUND(a.cost - a.kg * s.std_price, 0) AS price_variance, ROUND((a.kg - u.units * s.kg_per_unit) * s.std_price, 0) AS usage_variance
FROM standards s JOIN a ON a.material = s.material CROSS JOIN u ORDER BY s.material;
```

## Lỗi thường gặp

- dùng trung bình đơn giản của giá, bỏ qua lượng mua
- tính phần lượng theo giá thực tế nên hai phần không còn cộng lại đủ

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
