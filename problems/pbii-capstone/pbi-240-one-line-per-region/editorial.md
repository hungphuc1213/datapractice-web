## Walkthrough

Each part repeats something you know: `TREATAS` for the target, the fair comparison with last year, customers who left, and a `SUMX` that makes the Total the sum of its rows. Without `SUMX` the Total nets North's surplus against Central's gap, and 13.8 million of missing revenue shrinks to almost nothing. The rules in `SWITCH` are read from top to bottom, so the region without a target must come first. The percentage stays empty in the Total: 3.4% for the whole company would hide that Central needs 14.8%. The 10% is an assumption, not a result: write it on the page, next to the table.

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

Lost Revenue =
SUMX (
    FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue] ) ),
    [Revenue LY to Date]
)

Gap to Target =
SUMX (
    VALUES ( dim_customer[region] ),
    IF (
        NOT ISBLANK ( [Target to Date] ),
        MAX ( [Target to Date] - [Revenue], 0 )
    )
)

Win-back Needed % =
IF (
    HASONEVALUE ( dim_customer[region] ) && NOT ISBLANK ( [Gap to Target] ),
    DIVIDE ( [Gap to Target], [Lost Revenue] )
)

Recommendation =
IF (
    HASONEVALUE ( dim_customer[region] ),
    SWITCH (
        TRUE (),
        ISBLANK ( [Target to Date] ), "Assign a region",
        [Gap to Target] = 0, "Stay on plan",
        [Win-back Needed %] <= 0.1, "Win back customers",
        "Win back and find new customers"
    )
)
```

## Common mistakes

- the Total nets the surplus of one region against the gap of another
- Unknown has no target but is told to stay on plan
- the Total row gets a recommendation of its own
