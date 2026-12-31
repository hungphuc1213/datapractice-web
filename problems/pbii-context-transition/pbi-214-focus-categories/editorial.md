## Walkthrough

A filter in `CALCULATE` replaces the filter already on the same column. On the Beauty row, Beauty is replaced by the two focus categories, so every row shows their sum. `KEEPFILTERS` intersects instead: Beauty ∩ {Electronics, Fashion} is empty, and the cell is blank.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Focus Revenue =
CALCULATE (
    [Revenue],
    KEEPFILTERS ( dim_product[category] IN { "Electronics", "Fashion" } )
)
```

## Common mistakes

- no KEEPFILTERS: the same sum on every row
