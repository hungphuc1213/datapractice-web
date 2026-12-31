## Walkthrough

Only one relationship between two tables can be active. `USERELATIONSHIP` switches to the other one for this calculation only. Compare January: orders of the last days of December are shipped in January, so they move from one month to the next.

## Reference solution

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

## Common mistakes

- USERELATIONSHIP missing: both columns are the same
