## Hướng dẫn giải

Mẫu số `[Total Orders]` không có bộ lọc status: nó đếm mọi đơn của kênh.

## Lời giải mẫu

```dax
Total Orders = COUNTROWS ( fact_orders )

Cancelled Orders =
CALCULATE ( [Total Orders], fact_orders[status] = "Cancelled" )

Cancellation Rate = DIVIDE ( [Cancelled Orders], [Total Orders] )
```

## Lỗi hay gặp

- Chia cho số đơn Completed
