## Hướng dẫn giải

Mức trung bình phải được tính **trước khi** `FILTER` chạy. Nếu viết bên trong `FILTER`, `[Avg Revenue per Customer]` là measure nằm trong row context nên bị lọc về đúng khách hiện tại: mỗi khách bị so với chính doanh thu của mình, và không ai cao hơn. `VAR` đặt bên ngoài giữ được mức trung bình của cả vùng.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Avg Revenue per Customer =
AVERAGEX ( VALUES ( fact_orders[customer_id] ), [Revenue] )

Customers above Avg =
VAR RegionAverage = [Avg Revenue per Customer]
RETURN
    COUNTROWS (
        FILTER (
            VALUES ( fact_orders[customer_id] ),
            [Revenue] > RegionAverage
        )
    )
```

## Lỗi hay gặp

- Tính trung bình bên trong FILTER: khách nào cũng so với chính mình
