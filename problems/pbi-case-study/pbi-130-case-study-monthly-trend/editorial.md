## Walkthrough

Put the month number on the axis so the months are in calendar order. The three measures come from the DAX topic: the capstone reuses them on one page.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Revenue LY =
CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )

Revenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )
```

## Common mistakes

- growth over all statuses
