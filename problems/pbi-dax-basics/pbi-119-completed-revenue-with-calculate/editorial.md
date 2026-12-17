## Walkthrough

`CALCULATE` evaluates `[Total Revenue]` with one more filter, `status = "Completed"`, added to the filters of the cell (here the year).

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )
```

## Common mistakes

- no status filter
