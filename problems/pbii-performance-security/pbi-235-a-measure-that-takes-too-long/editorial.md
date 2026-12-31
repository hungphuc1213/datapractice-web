## Walkthrough

There are thousands of orders but only a few hundred customers. The column computes the average once per customer, and `RELATED` reads it for each order. The price: columns take memory and do **not** react to slicers. Here that is what we want, because the average covers all years. A column with two different values also compresses very well. In Power BI Desktop, View > Performance Analyzer shows how long each visual takes before and after.

## Reference solution

```dax
dim_customer[average_order] =
CALCULATE ( AVERAGE ( fact_orders[sales_amount] ), fact_orders[status] = "Completed" )

fact_orders[order_size] =
IF (
    fact_orders[sales_amount] > 2 * RELATED ( dim_customer[average_order] ),
    "Large",
    "Normal"
)

Orders = CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Completed" )

Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)
```

## Common mistakes

- without CALCULATE the column holds the average of the whole company
- the average includes cancelled and returned orders
