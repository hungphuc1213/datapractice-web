## Hướng dẫn giải

Measure không được lưu sẵn: nó được tính ở từng ô của visual với bộ lọc của ô đó. Ở dòng `App`, measure chỉ cộng các đơn của kênh App.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )
```

## Lỗi hay gặp

- Đếm đơn thay vì cộng doanh số
