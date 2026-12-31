## Hướng dẫn giải

Giữa hai bảng chỉ một quan hệ được hoạt động. `USERELATIONSHIP` chuyển sang quan hệ kia cho riêng phép tính này. Hãy nhìn tháng 1: đơn đặt những ngày cuối tháng 12 được giao trong tháng 1, nên doanh thu dời từ tháng này sang tháng khác.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Shipped Revenue =
CALCULATE (
    [Revenue],
    USERELATIONSHIP ( fact_orders[ship_date], dim_date[date] )
)
```

## Lỗi hay gặp

- Thiếu USERELATIONSHIP: hai cột giống hệt nhau
