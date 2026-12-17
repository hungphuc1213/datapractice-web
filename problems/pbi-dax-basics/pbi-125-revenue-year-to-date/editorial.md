## Walkthrough

In the June 2025 row, `TOTALYTD` replaces June with January 1st → June 30th 2025. Time intelligence uses the date column of the marked date table, `dim_date[date]`, never `fact_orders[order_date]`.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Revenue YTD = TOTALYTD ( [Revenue], dim_date[date] )
```

## Common mistakes

- YTD over all statuses
