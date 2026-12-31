## Hướng dẫn giải

`FILTER` kiểm tra từng khách mua trong tháng. Với mỗi khách, điều kiện thứ hai tính doanh thu của mọi ngày trước tháng đó. `ALL ( dim_date )` gỡ bộ lọc tháng của dòng để nhìn lại được quá khứ. (Với bảng Date đã đánh dấu, điều kiện trên cột `date` tự làm việc này, nhưng viết rõ ra thì công thức dễ đọc và an toàn hơn.) Chỉ nhìn tháng liền trước là chưa đủ: khách quen nghỉ mua một tháng sẽ bị tính thành khách mới.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Buyers = CALCULATE ( DISTINCTCOUNT ( fact_orders[customer_id] ), fact_orders[status] = "Completed" )

New Customers =
VAR MonthStart = MIN ( dim_date[date] )
RETURN
    COUNTROWS (
        FILTER (
            VALUES ( fact_orders[customer_id] ),
            NOT ISBLANK ( [Revenue] )
                && ISBLANK (
                    CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] < MonthStart )
                )
        )
    )
```

## Lỗi hay gặp

- Chỉ xét tháng liền trước: khách quen nghỉ một tháng bị tính là khách mới
