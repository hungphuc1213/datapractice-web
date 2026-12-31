## Hướng dẫn giải

Bây giờ một sản phẩm có nhiều dòng, nên chỉ `product_id` thì không còn tìm ra một mức giá: phải xét thêm ngày. Hai dòng `VAR` giữ lại giá trị của đơn đang xét trước khi `FILTER` duyệt qua `cost_history`. Mỗi ngày chỉ có đúng một phiên bản hiệu lực, nên `MAXX` chỉ để đọc giá trị đó ra.

## Lời giải mẫu

```dax
fact_orders[cost_at_order] =
VAR ThisProduct = fact_orders[product_id]
VAR ThisDate = fact_orders[order_date]
RETURN
    MAXX (
        FILTER (
            cost_history,
            cost_history[product_id] = ThisProduct
                && cost_history[valid_from] <= ThisDate
                && cost_history[valid_to] >= ThisDate
        ),
        cost_history[unit_cost]
    )

Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Margin % (Current Cost) =
VAR Cost =
    CALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = "Completed" )
RETURN
    DIVIDE ( [Revenue] - Cost, [Revenue] )

Margin % (Cost at Order) =
VAR Cost =
    CALCULATE (
        SUMX ( fact_orders, fact_orders[quantity] * fact_orders[cost_at_order] ),
        fact_orders[status] = "Completed"
    )
RETURN
    DIVIDE ( [Revenue] - Cost, [Revenue] )
```

## Lỗi hay gặp

- Không xét ngày: đơn nào cũng lấy mức giá vốn cao nhất của sản phẩm
