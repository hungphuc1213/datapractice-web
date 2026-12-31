## Walkthrough

Each `CALCULATETABLE` returns a list of customers: the buyers of this year and the buyers of last year. `INTERSECT` keeps those on both lists, `EXCEPT` those only on the first. The order matters for `EXCEPT`: swapped, it returns the customers who are **new** compared with last year.

## Reference solution

```dax
Kept Customers =
COUNTROWS (
    INTERSECT (
        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed" ),
        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed", SAMEPERIODLASTYEAR ( dim_date[date] ) )
    )
)

Lost Customers =
COUNTROWS (
    EXCEPT (
        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed", SAMEPERIODLASTYEAR ( dim_date[date] ) ),
        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed" )
    )
)
```

## Common mistakes

- EXCEPT the wrong way round: new customers, not lost ones
- cancelled and returned orders count as purchases
