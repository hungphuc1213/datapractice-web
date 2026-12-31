## Walkthrough

`FILTER` over the customers calls both measures once per customer: context transition does the work. Customers who kept buying spent slightly **more** (+10.9 million). The drop comes from customers who left: −408.0 million, and only 321.2 million came in to replace them. That changes the advice completely, from "offer discounts" to "bring people back". `Kept` is calculated as the rest, so the three parts always add up. Use `VALUES ( dim_customer[customer_id] )`, not `VALUES ( fact_orders[customer_id] )`: the latter only knows customers with an order in 2026, so most of those who left would be missing.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue LY to Date =
VAR LastOrder = CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        [Revenue],
        SAMEPERIODLASTYEAR (
            FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )
        )
    )

Change = [Revenue] - [Revenue LY to Date]

Lost =
-SUMX (
    FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue] ) ),
    [Revenue LY to Date]
)

Gained =
SUMX (
    FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue LY to Date] ) ),
    [Revenue]
)

Kept = [Change] - [Lost] - [Gained]
```

## Common mistakes

- fact_orders only knows customers with an order in 2026: most lost customers are missing
- compares with the whole of 2025: far too many customers look lost
- Lost is positive, so the parts no longer add up
