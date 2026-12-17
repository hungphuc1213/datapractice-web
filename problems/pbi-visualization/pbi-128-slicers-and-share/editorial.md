## Walkthrough

Slicers are filters on the page: every measure sees them. `ALL` inside a measure removes one of them for that measure only, which is how a card can show "all categories" while the page is filtered on Fashion.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

All Categories =
CALCULATE ( [Total Revenue], ALL ( dim_product[category] ) )

Category Share = DIVIDE ( [Total Revenue], [All Categories] )
```

## Common mistakes

- ALL on the whole product table and the date table
