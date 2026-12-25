# DAX & evaluation context

In 2025 UrbanCart's orders grew by 27% while average order value (AOV) fell by 13%. The CEO asks for the AOV over both years. An analyst averages the two years and answers 1,100,967, but the report says 1,091,659. The report is right, and the reason is **evaluation context**, the most important idea in DAX.

![AOV by year with its total row](/pbi/visual-116.webp)

Once you understand it, you can explain why each cell shows the number it does, decide between a measure and a column, and change the scope of a calculation with `CALCULATE`.

## Measure and calculated column

| | Calculated column | Measure |
|---|---|---|
| Evaluated | At refresh, stored in the model | When a visual queries it |
| Context | Row context | Filter context |
| Cost | Memory | CPU at query time |
| Use for | Slicers, axes, grouping | Every aggregated number |

![The order_size calculated column: one value per row](/pbi/dax-column.webp)

To decide quickly, ask what you need the value for. If it is for filtering or grouping, create a column. If you need a number that reacts to the reader's filters, write a measure.

```dax
-- Calculated column
fact_orders[discount_amount] =
fact_orders[quantity] * fact_orders[unit_price] - fact_orders[sales_amount]

-- Measure
Units Sold = SUM ( fact_orders[quantity] )
```

When a column has to sort rows into several bands, use `SWITCH ( TRUE (), … )`. It checks the conditions from top to bottom and stops at the first true one, just like a conditional column in Power Query:

```dax
fact_orders[basket_type] =
SWITCH (
    TRUE (),
    fact_orders[quantity] >= 5, "Bulk",
    fact_orders[quantity] >= 2, "Several items",
    "Single item"
)
```

If `>= 2` came first, an order with 6 items would stop there and the "Bulk" group would stay empty.

## Common aggregation functions

| Function | Returns | Example |
|---|---|---|
| `SUM` | Total of a numeric column | Revenue |
| `AVERAGE` | Mean, ignoring blanks | Items per order |
| `COUNTROWS` | Number of rows in a table | Orders, since each row is one order |
| `DISTINCTCOUNT` | Number of different values in a column | Customers who bought |
| `DIVIDE` | A division that is blank when the denominator is 0 | AOV, cancellation rate |

`COUNT` counts too, but it counts the cells that have a value. A customer with three orders is counted three times by `COUNT ( fact_orders[customer_id] )` and once by `DISTINCTCOUNT`.

## Which rows does a cell see?

DAX has two kinds of context. **Row context** says which row the formula is standing on; it exists in calculated columns and in functions that go row by row, such as `SUMX`. **Filter context** says which rows the formula can see; it is created by the rows and columns of the visual, slicers and `CALCULATE`.

![One formula, one filter context per cell](/pbi/visual-113.webp)

With the same measure, the `App` cell only sees App orders, while the Total row sees every order. The Total is calculated again from scratch on all the data; it does not add the rows above it. Round numbers make this easier to see:

| Year | Revenue | Orders | AOV |
|---|---|---|---|
| 2024 | 12,000 | 10 | 1,200 |
| 2025 | 20,000 | 20 | 1,000 |
| Total | 32,000 | 30 | 1,067 |

The average of 1,200 and 1,000 is 1,100. The Total, however, divides 32,000 by 30 orders and gets 1,067, because 2025 has twice as many orders and therefore weighs more. This is exactly where the analyst in the opening story went wrong.

## Which numbers can be added?

| Type | Example | Can rows be added? |
|---|---|---|
| Additive | Revenue, number of orders | Yes |
| Non-additive | AOV, Margin %, Cancellation Rate | No, recompute from numerator and denominator |
| Distinct count | Number of customers | No, one customer may buy in both years |

![415 + 460 customers, yet the total is 511](/pbi/visual-114.webp)

In the picture, 2024 has 415 customers and 2025 has 460, yet the total is only 511 because many people bought in both years. The same goes for rates: divide the total numerator by the total denominator instead of averaging the rates.

## Build measures in layers

Write the base measures first, then use them to create KPIs:

```dax
Units Sold = SUM ( fact_orders[quantity] )
Total Orders = COUNTROWS ( fact_orders )
Units per Order = DIVIDE ( [Units Sold], [Total Orders] )
```

When a base definition changes, the KPIs above it update by themselves. `DIVIDE` returns a blank when the denominator is 0, so the visual shows no error.

## Change the filters with CALCULATE

`CALCULATE` evaluates an expression after adjusting the filters.

![The Cancelled Orders measure in the formula bar](/pbi/dax-measure.webp)

```dax
Returned Revenue =
CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = "Returned" )
```

If the filter you add is on a different column from the visual's, both filters apply. If it is on the same column, the one in `CALCULATE` replaces the cell's filter. The table below looks at `Returned Revenue` in a visual with one row per channel:

| Cell | Filter from the visual | Filter from `CALCULATE` | Rows counted |
|---|---|---|---|
| App | channel = App | status = Returned | Returned App orders |
| Total | none | status = Returned | All returned orders |

Now put `status` on the rows instead of `channel`. *Completed*, *Cancelled* and *Returned* all show the same number, the revenue of returned orders. Many people take this for a bug the first time, but it is the replacement rule at work. When you want to keep both filters, add `KEEPFILTERS`.

## Shares with ALL

To calculate a share, the denominator has to drop the row's filter while keeping the page's filters, such as the selected year.

![Revenue All Regions keeps 2025 and drops the region filter](/pbi/all-regions.webp)

| Expression | Filters removed |
|---|---|
| `ALL ( dim_customer[region] )` | The `region` column only |
| `ALL ( dim_customer )` | Every column of `dim_customer` |
| `ALL ( fact_orders )` | Every filter reaching the fact, the year included |

Choose the narrowest scope that does the job. To check, add up the rows and see whether they make 100%.

## Comparisons over time

| Function | Meaning | On the 03/2025 row |
|---|---|---|
| `TOTALYTD` | Accumulated since January 1st | Jan 1 to Mar 31, 2025 |
| `SAMEPERIODLASTYEAR` | Same period last year | March 2024 |
| `DATEADD ( …, -1, MONTH )` | Shift by any interval | February 2025 |

```dax
Orders YTD = TOTALYTD ( [Total Orders], dim_date[date] )
Orders LY = CALCULATE ( [Total Orders], SAMEPERIODLASTYEAR ( dim_date[date] ) )
```

These functions need the date column of the marked Date table, not the date column in the fact table.

![The Total row says 109.0% because it compares two years with one](/pbi/ly-blank.webp)

Look carefully at the Total row in the result. The data starts in 2024, so that year has nothing to compare with. The Total therefore compares two years of revenue with 2024 alone and gets 109.0%, a number without meaning. The real growth is on the 2025 row: 9.0%.

Write growth as `DIVIDE ( [Total Orders] - [Orders LY], [Orders LY] )`. The form `DIVIDE ( [Total Orders], [Orders LY] ) - 1` gives the same result when last year has data. When it does not, `DIVIDE` returns a blank, subtracting 1 turns it into -1, and the first year shows growth of -100% although the business lost no orders at all.

## Write readable DAX

When you refer to a column, include the table name, as in `fact_orders[status]`. For a measure write only `[Revenue]`, so readers can tell the two apart. Name measures in the users' own words, start a new line for each argument, and always test with a number you already know before publishing.

> [!TRY]
>
> The team wants to know what share of all orders was completed. Write a measure that is right for every channel and on the total row.

> [!ANSWER]
>
> ```dax
> Completed Share =
> DIVIDE (
>     CALCULATE ( [Total Orders], fact_orders[status] = "Completed" ),
>     [Total Orders]
> )
> ```
>
> Both the numerator and the denominator keep the channel filter, and only the numerator adds the status condition. On the total row both are recalculated over all channels. Format the result as a percentage; there is no need to multiply by 100.

## In short

Every cell of a visual has its own filters, including the total row. `CALCULATE` adds or replaces filters and `ALL` removes them. Rates are always total over total, and comparisons over time need a complete Date table.
