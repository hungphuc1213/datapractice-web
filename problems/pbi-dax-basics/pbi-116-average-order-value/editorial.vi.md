## Hướng dẫn giải

Measure có thể dùng lại measure khác: `[Total Revenue]` và `[Total Orders]` được tính trong cùng một ô rồi chia cho nhau. `DIVIDE` trả về BLANK thay vì lỗi khi mẫu số bằng 0.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Total Orders = COUNTROWS ( fact_orders )

AOV = DIVIDE ( [Total Revenue], [Total Orders] )
```

## Lỗi hay gặp

- Chia cho số khách hàng
