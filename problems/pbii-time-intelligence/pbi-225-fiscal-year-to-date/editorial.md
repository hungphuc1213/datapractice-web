## Walkthrough

The second argument of `DATESYTD` is the **last** day of the fiscal year, written month-day. January 2025 therefore contains July to January, and the total restarts in July. `TOTALYTD ( [Revenue], dim_date[date], "06-30" )` returns the same.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue FYTD =
CALCULATE ( [Revenue], DATESYTD ( dim_date[date], "06-30" ) )
```

## Common mistakes

- calendar year: the total restarts in January
