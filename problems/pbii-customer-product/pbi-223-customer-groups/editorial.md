## Walkthrough

A group that goes on the rows of a visual must be a **column**, because a measure cannot be used there. The two helper columns use `CALCULATE` to turn the customer of the row into a filter; without it, everyone would get the totals of the whole company. In `SWITCH`, test `No order` first and `Loyal` before `At risk`: the first true condition wins.

## Reference solution

```dax
dim_customer[order_count] =
CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Completed" )

dim_customer[last_order] =
CALCULATE ( MAX ( fact_orders[order_date] ), fact_orders[status] = "Completed" )

dim_customer[customer_group] =
VAR DaysSince =
    DATEDIFF ( dim_customer[last_order], DATE ( 2026, 6, 30 ), DAY )
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( dim_customer[order_count] ), "No order",
        dim_customer[order_count] >= 5 && DaysSince <= 120, "Loyal",
        dim_customer[order_count] >= 5, "At risk",
        "Occasional"
    )

Customers = COUNTROWS ( dim_customer )

Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)
```

## Common mistakes

- At risk is tested first and swallows the loyal customers
- orders of every status are counted
