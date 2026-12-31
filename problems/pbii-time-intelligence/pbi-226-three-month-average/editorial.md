## Walkthrough

`EDATE` goes back two months from the **first** day of the month, so the window always holds three whole months. `DATESINPERIOD ( …, MAX ( dim_date[date] ), -3, MONTH )` counts back from the **last** day: from 28 February it reaches 28 November, and 29 and 30 November slip in as a fourth month. `AVERAGEX` then gives one value per month. Use `month_start` and not `month`: the number 12 exists in every year, while a start date names one month of one year. Without the `IF`, July 2026 would still show the average of May and June.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue 3M Avg =
VAR Last3Months =
    DATESBETWEEN (
        dim_date[date],
        EDATE ( MIN ( dim_date[date] ), -2 ),
        MAX ( dim_date[date] )
    )
RETURN
    IF (
        NOT ISBLANK ( [Revenue] ),
        CALCULATE ( AVERAGEX ( VALUES ( dim_date[month_start] ), [Revenue] ), Last3Months )
    )
```

## Common mistakes

- the sum of three months, not the average
- future months are filled with old values
- counting back from the last day: February, April and June get days of a fourth month
