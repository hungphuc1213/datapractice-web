## Walkthrough

`SAMEPERIODLASTYEAR` keeps the date and changes the weekday. `DATEADD` with −364 days keeps the weekday. Use the first for months and quarters, the second for daily figures. Holidays that move, such as Tết, need their own mapping table: neither formula knows them.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue 52W Ago =
CALCULATE ( [Revenue], DATEADD ( dim_date[date], -364, DAY ) )
```

## Common mistakes

- same date, other weekday
