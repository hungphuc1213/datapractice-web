## Hướng dẫn giải

Giữ tử số và mẫu số trên cùng một tập đơn: doanh thu hoàn tất chia cho mọi đơn sẽ làm AOV thấp đi.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Total Orders = COUNTROWS ( fact_orders )

Completed Orders =
CALCULATE ( [Total Orders], fact_orders[status] = "Completed" )

Completed Cost =
CALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = "Completed" )

AOV (Completed) = DIVIDE ( [Revenue], [Completed Orders] )

Margin % (Completed) = DIVIDE ( [Revenue] - [Completed Cost], [Revenue] )
```

## Lỗi hay gặp

- AOV chia cho mọi đơn
