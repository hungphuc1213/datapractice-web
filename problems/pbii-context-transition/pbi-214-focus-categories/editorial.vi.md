## Hướng dẫn giải

Bộ lọc trong `CALCULATE` thay thế bộ lọc sẵn có trên cùng cột. Ở dòng Beauty, Beauty bị thay bằng hai ngành trọng tâm nên dòng nào cũng hiện tổng của hai ngành. `KEEPFILTERS` lấy phần giao: Beauty ∩ {Electronics, Fashion} là rỗng nên ô để trống.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Focus Revenue =
CALCULATE (
    [Revenue],
    KEEPFILTERS ( dim_product[category] IN { "Electronics", "Fashion" } )
)
```

## Lỗi hay gặp

- Thiếu KEEPFILTERS: dòng nào cũng ra cùng một tổng
