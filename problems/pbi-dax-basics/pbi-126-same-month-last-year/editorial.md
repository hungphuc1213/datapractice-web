## Walkthrough

`SAMEPERIODLASTYEAR` shifts the dates of the cell back one year: the June 2025 row shows June 2024.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Revenue LY =
CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )
```

## Common mistakes

- shifts one month instead of one year
