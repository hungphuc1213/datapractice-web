## Hướng dẫn giải

Bốn kênh cộng lại bằng 100%: cách kiểm tra nhanh mẫu số đã đúng chưa.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Channel % =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_channel ) ) )
```

## Lỗi hay gặp

- Tỷ trọng trên doanh thu mọi status
