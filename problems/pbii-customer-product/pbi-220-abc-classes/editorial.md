## Walkthrough

`ADDCOLUMNS` builds a small table in memory: 60 products with their revenue. `ThisRevenue` holds the value of the current row, and `FILTER` keeps the products that sell at least as much. Without `ALL`, that table would contain one product and every row would show 100%. In `SWITCH ( TRUE (), … )` the first true condition wins, so the limits go from low to high.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Cumulative % =
VAR ThisRevenue = [Revenue]
VAR Products =
    ADDCOLUMNS ( ALL ( dim_product[product_name] ), "@Revenue", [Revenue] )
RETURN
    DIVIDE (
        SUMX ( FILTER ( Products, [@Revenue] >= ThisRevenue ), [@Revenue] ),
        SUMX ( Products, [@Revenue] )
    )

Class =
SWITCH (
    TRUE (),
    [Cumulative %] <= 0.8, "A",
    [Cumulative %] <= 0.95, "B",
    "C"
)
```

## Common mistakes

- without ALL every product is 100% of itself, class C
- adds up from the bottom: the weakest products become class A
