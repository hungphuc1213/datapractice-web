## Walkthrough

`RANKX` calculates `[Revenue]` for every row of the table in its first argument and looks up where the current product stands. `VALUES ( dim_product[product_name] )` contains only the product of the row, so each product competes with itself. `ALL` brings the other 59 back. The default order is descending, so the highest value gets rank 1.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Product Rank = RANKX ( ALL ( dim_product[product_name] ), [Revenue] )
```

## Common mistakes

- VALUES holds one product: everything ranks 1
- ascending order: the weakest product is number 1
