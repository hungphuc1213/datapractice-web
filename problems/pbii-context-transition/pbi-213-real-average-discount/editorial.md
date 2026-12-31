## Walkthrough

`SUMX` multiplies on each row, then adds. Multiplying the totals, `SUM ( quantity ) * SUM ( unit_price )`, mixes the quantity of one order with the price of another. No measure is called inside `SUMX`, so there is no context transition here: the row context is enough.

## Reference solution

```dax
Simple Avg Discount % = AVERAGE ( fact_orders[discount_pct] ) / 100

Weighted Discount % =
VAR Gross =
    SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )
VAR Discount =
    SUMX (
        fact_orders,
        fact_orders[quantity] * fact_orders[unit_price] * fact_orders[discount_pct] / 100
    )
RETURN
    DIVIDE ( Discount, Gross )
```

## Common mistakes

- the totals are multiplied instead of the rows
