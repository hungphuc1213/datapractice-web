## Walkthrough

The average must be computed **before** `FILTER` starts. Written inside `FILTER`, `[Avg Revenue per Customer]` is a measure in a row context, so it is filtered to the current customer: each customer is compared with their own revenue, and nobody is above it. The `VAR` outside keeps the average of the region.

## Reference solution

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

## Common mistakes

- the average is computed inside FILTER: every customer is compared with themselves
