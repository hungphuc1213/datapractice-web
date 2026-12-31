## Walkthrough

`SAMEPERIODLASTYEAR` moves the month on the row back by one year, and `[Revenue 12M]` then builds its own window from there. That is why a measure can be reused: it always starts from the filters it receives. The window is counted from the first day of the month. Counted from the last day, 28 February 2025 minus twelve months would let 29 February 2024 in. From July on, `Now` is blank and the `IF` keeps the growth from showing −100%.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue 12M =
IF (
    NOT ISBLANK ( [Revenue] ),
    CALCULATE (
        [Revenue],
        DATESBETWEEN ( dim_date[date], EDATE ( MIN ( dim_date[date] ), -11 ), MAX ( dim_date[date] ) )
    )
)

Revenue 12M Growth % =
VAR Now = [Revenue 12M]
VAR YearBefore =
    CALCULATE ( [Revenue 12M], SAMEPERIODLASTYEAR ( dim_date[date] ) )
RETURN
    IF ( NOT ISBLANK ( Now ), DIVIDE ( Now - YearBefore, YearBefore ) )
```

## Common mistakes

- year to date instead of twelve months
- compared with the previous month instead of the previous year
