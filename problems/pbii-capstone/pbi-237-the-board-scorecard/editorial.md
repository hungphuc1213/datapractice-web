## Walkthrough

Both sides of a ratio must cover the same scope. `SUMX` visits the regions one by one and only adds the revenue of those with a target, so the Total compares three regions with the targets of three regions. The result drops from 100.9% to 99.9%: small in size, but "reached" becomes "missed". The target is cut at the last order date for the same reason. Six months of revenue against twelve months of target would show about 40%.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Target to Date =
VAR LastOrder = CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        SUM ( fact_target[target_amount] ),
        TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] ),
        FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )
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

Achievement % =
VAR RevenueWithTarget =
    SUMX (
        VALUES ( dim_customer[region] ),
        IF ( NOT ISBLANK ( [Target to Date] ), [Revenue] )
    )
RETURN
    DIVIDE ( RevenueWithTarget, [Target to Date] )

Growth % = DIVIDE ( [Revenue] - [Revenue LY to Date], [Revenue LY to Date] )
```

## Common mistakes

- the Total includes revenue of a region without a target
- six months of revenue against the target of the whole year
- growth against the whole of 2025
