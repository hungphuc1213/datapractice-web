## Hướng dẫn giải

Cột nhân quantity với unit_price của chính dòng đó (row context); measure cộng cả cột trong từng ô của visual (filter context). So với `sales_amount`, phần chênh lệch chính là tổng tiền giảm giá.

## Lời giải mẫu

```dax
fact_orders[gross_amount] = fact_orders[quantity] * fact_orders[unit_price]

Gross Amount = SUM ( fact_orders[gross_amount] )
```

## Lỗi hay gặp

- Cộng nhầm sales_amount (đã giảm giá)
