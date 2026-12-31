## Walkthrough

A product now has several rows, so `product_id` alone no longer finds one cost: the date must be tested too. The two `VAR` lines keep the values of the current order before `FILTER` starts to walk through `cost_history`. Exactly one version is valid on a given day, so `MAXX` just reads it.

## Reference solution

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

## Common mistakes

- the date is not tested: every order takes the highest cost of the product
