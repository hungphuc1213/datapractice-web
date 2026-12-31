## Walkthrough

Power BI does not add the rows to get the Total: it evaluates the measure again without the category filter. There the revenue of the whole company passes the threshold once instead of once per category. `SUMX` over `VALUES ( dim_product[category] )` computes the bonus per category and then adds, on the Total row as well.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Bonus =
SUMX (
    VALUES ( dim_product[category] ),
    MAX ( [Revenue] - 100000000, 0 ) * 0.02
)
```

## Common mistakes

- the Total applies the threshold once to the whole company
