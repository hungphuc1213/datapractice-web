## Hướng dẫn giải

Ba cột nhỏ dễ kiểm tra hơn một công thức dài: đơn đầu tiên, quý của đơn đó, và đơn kế tiếp. `FirstOrder` được cất vào biến vì bên trong `CALCULATE`, ngày đặt hàng thay đổi. Hãy cẩn thận với cohort cuối: khách bắt đầu từ tháng 6/2026 chưa có đủ 90 ngày, nên tỷ lệ của họ thấp hơn thực tế.

## Lời giải mẫu

```dax
dim_customer[first_order] =
CALCULATE ( MIN ( fact_orders[order_date] ), fact_orders[status] = "Completed" )

dim_customer[cohort] =
IF (
    ISBLANK ( dim_customer[first_order] ),
    "No order",
    YEAR ( dim_customer[first_order] ) & "-Q" & QUARTER ( dim_customer[first_order] )
)

dim_customer[second_order] =
VAR FirstOrder = dim_customer[first_order]
RETURN
    CALCULATE (
        MIN ( fact_orders[order_date] ),
        fact_orders[status] = "Completed",
        fact_orders[order_date] > FirstOrder
    )

Cohort Size = COUNTROWS ( dim_customer )

Back in 90 Days % =
DIVIDE (
    COUNTROWS (
        FILTER (
            dim_customer,
            NOT ISBLANK ( dim_customer[second_order] )
                && dim_customer[second_order] <= dim_customer[first_order] + 90
        )
    ),
    [Cohort Size]
)
```

## Lỗi hay gặp

- Không giới hạn 90 ngày: quay lại lúc nào cũng được tính
- Chia cohort theo ngày đăng ký thay vì đơn đầu tiên
