## Walkthrough

`FILTER` checks the customers of the month one by one. For each one, the second condition calculates the revenue of all days before the month. `ALL ( dim_date )` removes the month of the row, so the past becomes visible. (On a marked date table, a filter on `date` does this by itself, but writing it out keeps the formula readable and safe.) Looking only at the previous month is not enough: a regular customer who skipped one month would count as new.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Buyers = CALCULATE ( DISTINCTCOUNT ( fact_orders[customer_id] ), fact_orders[status] = "Completed" )

New Customers =
VAR MonthStart = MIN ( dim_date[date] )
RETURN
    COUNTROWS (
        FILTER (
            VALUES ( fact_orders[customer_id] ),
            NOT ISBLANK ( [Revenue] )
                && ISBLANK (
                    CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] < MonthStart )
                )
        )
    )
```

## Common mistakes

- only the previous month is checked: regulars who skipped a month look new
