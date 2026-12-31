## Walkthrough

Stock is a balance: it can be added across categories but not across time. `LASTNONBLANK` looks for the last date with a value and `CALCULATE` keeps only that day. `LASTDATE` is not enough: in the Total row it returns 31 December 2026, a day without a count. Bank balances and headcount work the same way.

## Reference solution

```dax
Closing Stock =
CALCULATE (
    SUM ( fact_stock[stock_units] ),
    LASTNONBLANK ( dim_date[date], CALCULATE ( SUM ( fact_stock[stock_units] ) ) )
)
```

## Common mistakes

- adds up the three counts of the quarter
- LASTDATE takes the last calendar day, which may have no count
