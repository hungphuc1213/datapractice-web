## Walkthrough

Two kinds of numbers meet here. Stock is a balance, so take the last count. Units sold are a flow, so add them up over a period. The period has to start from the last order date. `MAX ( dim_date[date] )` is 31 December 2026, and twelve months back from there contain only six months of sales. `DATESINPERIOD` is safe here because 30 June minus twelve months is again 30 June, so the window starts on 1 July.

## Reference solution

```dax
Closing Stock =
CALCULATE (
    SUM ( fact_stock[stock_units] ),
    LASTNONBLANK ( dim_date[date], CALCULATE ( SUM ( fact_stock[stock_units] ) ) ),
    TREATAS ( VALUES ( dim_product[category] ), fact_stock[category] )
)

Avg Monthly Units =
VAR LastOrder = CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        SUM ( fact_orders[quantity] ),
        fact_orders[status] = "Completed",
        DATESINPERIOD ( dim_date[date], LastOrder, -12, MONTH )
    ) / 12

Months of Cover = DIVIDE ( [Closing Stock], [Avg Monthly Units] )

Purchasing =
SWITCH (
    TRUE (),
    [Months of Cover] > 24, "Stop buying",
    [Months of Cover] > 12, "Buy less",
    "Keep buying"
)
```

## Common mistakes

- the window ends on 31 December 2026: only six months of sales, divided by 12
- adds up six counts of the same goods
- cancelled and returned orders count as sold
