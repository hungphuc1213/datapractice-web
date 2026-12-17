## Hướng dẫn giải

Mỗi dòng của `fact_orders` là một đơn, nên đếm dòng là đếm đơn. `COUNT ( fact_orders[customer_id] )` lại đếm số dòng; `DISTINCTCOUNT` đếm mỗi khách một lần.

## Lời giải mẫu

```dax
Total Orders = COUNTROWS ( fact_orders )

Customers = DISTINCTCOUNT ( fact_orders[customer_id] )
```

## Lỗi hay gặp

- Dùng COUNT thay vì DISTINCTCOUNT
