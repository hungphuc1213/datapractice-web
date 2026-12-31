## Walkthrough

A `VAR` is computed once, where it is written, and never changes afterwards. `CALCULATE ( ThisMonth, DATEADD ( … ) )` therefore returns this month again, and the growth is always 0%. Shift the **measure**, then store the result. The `IF` handles July: blank − June would otherwise be −100%.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue PM = CALCULATE ( [Revenue], DATEADD ( dim_date[date], -1, MONTH ) )

MoM % =
VAR ThisMonth = [Revenue]
VAR LastMonth = [Revenue PM]
RETURN
    IF (
        NOT ISBLANK ( ThisMonth ),
        DIVIDE ( ThisMonth - LastMonth, LastMonth )
    )
```

## Common mistakes

- a VAR does not move with CALCULATE: the previous month equals this month
- a month without orders shows -100%
