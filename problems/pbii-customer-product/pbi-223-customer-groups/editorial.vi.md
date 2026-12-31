## Hướng dẫn giải

Nhóm khách nằm trên hàng của visual nên phải là một **cột**, vì measure không đặt lên hàng được. Hai cột phụ dùng `CALCULATE` để biến khách của dòng thành bộ lọc; thiếu nó, khách nào cũng nhận con số của cả công ty. Trong `SWITCH`, hãy xét `No order` đầu tiên và xét `Loyal` trước `At risk`: điều kiện đúng đầu tiên sẽ được chọn.

## Lời giải mẫu

```dax
dim_customer[order_count] =
CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Completed" )

dim_customer[last_order] =
CALCULATE ( MAX ( fact_orders[order_date] ), fact_orders[status] = "Completed" )

dim_customer[customer_group] =
VAR DaysSince =
    DATEDIFF ( dim_customer[last_order], DATE ( 2026, 6, 30 ), DAY )
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( dim_customer[order_count] ), "No order",
        dim_customer[order_count] >= 5 && DaysSince <= 120, "Loyal",
        dim_customer[order_count] >= 5, "At risk",
        "Occasional"
    )

Customers = COUNTROWS ( dim_customer )

Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)
```

## Lỗi hay gặp

- Xét At risk trước nên khách Loyal bị gom hết vào đó
- Đếm đơn ở mọi trạng thái
