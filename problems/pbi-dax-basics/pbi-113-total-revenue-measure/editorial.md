## Walkthrough

A measure is not stored: it is evaluated in each cell of the visual with that cell's filters. In the `App` row it only sums the orders of the App channel.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )
```

## Common mistakes

- counts orders instead of summing sales
