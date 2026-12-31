## Walkthrough

`TOPN` returns a table with five product names, and `CALCULATE` uses that table as a filter. The ranking is done inside the current filter context, so each region gets its own five. To fix the company-wide top five for every region, you would have to remove the region filter while ranking.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Top 5 Revenue =
CALCULATE (
    [Revenue],
    TOPN ( 5, ALL ( dim_product[product_name] ), [Revenue], DESC )
)

Top 5 Share % = DIVIDE ( [Top 5 Revenue], [Revenue] )
```

## Common mistakes

- the five weakest products
- the top five of the whole company for every region
