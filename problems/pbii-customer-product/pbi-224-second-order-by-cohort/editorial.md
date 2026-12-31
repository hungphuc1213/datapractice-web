## Walkthrough

Three small columns are easier to check than one long formula: the first order, its quarter, and the next order after it. `FirstOrder` is stored in a variable because inside `CALCULATE` the order dates change. Be careful with the last cohort: customers who started in June 2026 have not had 90 days yet, so their percentage is too low.

## Reference solution

```dax
dim_customer[first_order] =
CALCULATE ( MIN ( fact_orders[order_date] ), fact_orders[status] = "Completed" )

dim_customer[cohort] =
IF (
    ISBLANK ( dim_customer[first_order] ),
    "No order",
    YEAR ( dim_customer[first_order] ) & "-Q" & QUARTER ( dim_customer[first_order] )
)

dim_customer[second_order] =
VAR FirstOrder = dim_customer[first_order]
RETURN
    CALCULATE (
        MIN ( fact_orders[order_date] ),
        fact_orders[status] = "Completed",
        fact_orders[order_date] > FirstOrder
    )

Cohort Size = COUNTROWS ( dim_customer )

Back in 90 Days % =
DIVIDE (
    COUNTROWS (
        FILTER (
            dim_customer,
            NOT ISBLANK ( dim_customer[second_order] )
                && dim_customer[second_order] <= dim_customer[first_order] + 90
        )
    ),
    [Cohort Size]
)
```

## Common mistakes

- no 90-day limit: anyone who ever came back counts
- cohort by sign-up date instead of first order
