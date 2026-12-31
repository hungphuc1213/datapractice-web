## Walkthrough

The table does not filter any order. It only carries the choice, and `SELECTEDVALUE` reads it. Its second argument is the answer when several metrics, or none, are chosen. Without it the chart is empty when the page opens. In Power BI Desktop, a **field parameter** does the same job without DAX and keeps the number format of each measure.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Orders = CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Completed" )

Average Order Value = DIVIDE ( [Revenue], [Orders] )

Selected Metric =
SWITCH (
    SELECTEDVALUE ( metric_list[metric_name], "Revenue" ),
    "Revenue", [Revenue],
    "Orders", [Orders],
    "Average Order Value", [Average Order Value]
)
```

## Common mistakes

- no default: the Total is empty
- orders of every status
