## Hướng dẫn giải

`ALL` trên một cột chỉ gỡ bộ lọc của cột đó, nên slicer 2025 vẫn áp dụng cho mẫu số. `ALL ( fact_orders )` sẽ gỡ mọi bộ lọc đi tới bảng đơn hàng, kể cả năm.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Region % =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[region] ) ) )
```

## Lỗi hay gặp

- ALL(fact_orders) gỡ luôn bộ lọc năm
