## Hướng dẫn giải

`CALCULATE` tính `[Total Revenue]` với thêm một bộ lọc `status = "Completed"`, cộng vào các bộ lọc của ô (ở đây là năm).

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )
```

## Lỗi hay gặp

- Thiếu bộ lọc status
