## Walkthrough

`VALUES ( dim_date[month] )` is a table of twelve rows. For each one, the measure `[Revenue]` is evaluated for that month: calling a measure inside an iterator turns the current row into a filter. `AVERAGE ( fact_orders[sales_amount] )` answers another question, the average **order**.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Avg Monthly Revenue = AVERAGEX ( VALUES ( dim_date[month] ), [Revenue] )

Best Month Revenue = MAXX ( VALUES ( dim_date[month] ), [Revenue] )
```

## Common mistakes

- average order instead of average month
