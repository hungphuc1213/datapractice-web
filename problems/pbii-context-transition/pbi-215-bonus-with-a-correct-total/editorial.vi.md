## Hướng dẫn giải

Power BI không cộng các dòng để ra Total: nó tính lại measure khi không còn bộ lọc ngành hàng. Lúc đó doanh thu cả công ty chỉ trừ ngưỡng một lần thay vì mỗi ngành một lần. `SUMX` trên `VALUES ( dim_product[category] )` tính thưởng cho từng ngành rồi mới cộng, kể cả ở dòng Total.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Bonus =
SUMX (
    VALUES ( dim_product[category] ),
    MAX ( [Revenue] - 100000000, 0 ) * 0.02
)
```

## Lỗi hay gặp

- Dòng Total chỉ trừ ngưỡng một lần cho cả công ty
