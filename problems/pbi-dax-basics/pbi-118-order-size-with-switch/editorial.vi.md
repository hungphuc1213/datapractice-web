## Hướng dẫn giải

`SWITCH ( TRUE (), ... )` trả về kết quả của điều kiện đúng đầu tiên, nên xét ngưỡng cao nhất trước. Cột mới dùng làm hàng của visual được như mọi cột khác.

## Lời giải mẫu

```dax
fact_orders[order_size] =
SWITCH (
    TRUE (),
    fact_orders[sales_amount] >= 5000000, "Large",
    fact_orders[sales_amount] >= 1000000, "Medium",
    "Small"
)

Total Orders = COUNTROWS ( fact_orders )

Total Revenue = SUM ( fact_orders[sales_amount] )
```

## Lỗi hay gặp

- Xét Medium trước
