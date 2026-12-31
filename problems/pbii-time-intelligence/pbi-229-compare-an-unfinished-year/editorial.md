## Walkthrough

First find the last day that has data. `ALL ( fact_orders )` makes it the same for every channel. Then cut the visible days at that date and only shift what is left back by one year. With the cut, the comparison is January–June against January–June, and it separates the channels that grow from those that really lose ground.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue LY to Date =
VAR LastOrder =
    CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        [Revenue],
        SAMEPERIODLASTYEAR (
            FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )
        )
    )

YoY % = DIVIDE ( [Revenue] - [Revenue LY to Date], [Revenue LY to Date] )
```

## Common mistakes

- six months against the full year 2025
