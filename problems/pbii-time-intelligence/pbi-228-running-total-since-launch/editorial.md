## Walkthrough

`TOTALYTD` restarts every year by design. For a total over all years, remove the date filters with `ALL ( dim_date )` and add your own condition: every day up to the last day of the row. `LastDay` is stored first, because after `ALL` the maximum would be the end of the whole table.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue to Date =
VAR LastDay = MAX ( dim_date[date] )
RETURN
    IF (
        NOT ISBLANK ( [Revenue] ),
        CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] <= LastDay )
    )
```

## Common mistakes

- TOTALYTD restarts every January
- the last day is read after ALL: every row shows the grand total
