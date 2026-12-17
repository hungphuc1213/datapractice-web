## Walkthrough

At year level `SAMEPERIODLASTYEAR` shifts the whole year. 2024 has no previous year in the date table, so its row is blank and the visual hides it.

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

- divides by this year's revenue
