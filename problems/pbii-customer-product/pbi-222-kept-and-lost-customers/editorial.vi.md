## Hướng dẫn giải

Mỗi `CALCULATETABLE` trả về một danh sách khách: người mua năm nay và người mua năm trước. `INTERSECT` giữ những ai có trong cả hai danh sách, `EXCEPT` giữ những ai chỉ có trong danh sách thứ nhất. Với `EXCEPT` thì thứ tự rất quan trọng: đảo lại, bạn nhận được những khách **mới** so với năm trước.

## Lời giải mẫu

```dax
Kept Customers =
COUNTROWS (
    INTERSECT (
        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed" ),
        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed", SAMEPERIODLASTYEAR ( dim_date[date] ) )
    )
)

Lost Customers =
COUNTROWS (
    EXCEPT (
        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed", SAMEPERIODLASTYEAR ( dim_date[date] ) ),
        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed" )
    )
)
```

## Lỗi hay gặp

- Đảo thứ tự trong EXCEPT: ra khách mới chứ không phải khách rời đi
- Tính cả đơn hủy và đơn trả là có mua
