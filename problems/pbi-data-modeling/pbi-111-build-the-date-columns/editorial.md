## Walkthrough

A calculated column is written `table[column] = formula` and computed once per row of its table (row context). `&` joins text: `"Q" & 2` gives `Q2`. The visual can then group by the new columns.

## Reference solution

```dax
dim_date[year] = YEAR ( dim_date[date] )

dim_date[quarter] = "Q" & QUARTER ( dim_date[date] )

Total Revenue = SUM ( fact_orders[sales_amount] )
```

## Common mistakes

- quarter without the Q prefix
