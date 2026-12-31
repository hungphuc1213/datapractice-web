# Customer and Product Analysis

UrbanCart sold 1,527.8 million in 2025. The buying team asks: "Which supplier should we negotiate with first?" Marketing asks: "How many of these customers are new?" Total revenue answers neither question.

Both need a comparison of **each product or customer with all the others**. This lesson covers four ways to compare: ranking, taking the top N, adding up from the top, and matching lists.

## 1. RANKX: which place, in which group?

`RANKX` takes a table and a calculation. It calculates the value for every row of the table and looks up where the current one stands.

```dax
Category Rank =
RANKX ( ALL ( dim_product[category] ), [Revenue] )
```

The table is where things go wrong. With categories on the rows of the visual, each row sees one category only. If you write `VALUES` instead of `ALL`, that category runs alone and always wins.

| category | Revenue | With `VALUES` | With `ALL` |
|---|---|---|---|
| Electronics | 566,700,500 | 1 | 1 |
| Home & Kitchen | 267,636,000 | 1 | 2 |
| Fashion | 250,445,850 | 1 | 3 |
| Beauty | 231,135,000 | 1 | 4 |
| Sports | 211,876,500 | 1 | 5 |

`ALLSELECTED` sits in between: it ranks among the categories the reader has picked in the slicer. Before you write the formula, ask "a rank among whom?"

When two rows are equal, both get rank 2 and the next one drops to 4. Add `DENSE` as the last argument if the next one should be 3.

## 2. TOPN: a small table used as a filter

`TOPN` does not return a number. It returns a **table** with the first N rows, which you hand to `CALCULATE`:

```dax
Top 5 Revenue =
CALCULATE (
    [Revenue],
    TOPN ( 5, ALL ( dim_product[product_name] ), [Revenue], DESC )
)
```

The five best of the 60 products bring in 387.8 million, or 25.4% of revenue in 2025. Put this measure next to the regions and each region gets **its own top five**, because `TOPN` ranks inside the filter of the row. If all regions should share one top five, remove the region filter while ranking.

> [!WARNING] TOPN can return more than N rows
>
> When two products tie for the last place, `TOPN` keeps both. That is rare with revenue but common with order counts. If you only want to hide rows in one visual, the **Top N** filter in the Filters pane is enough and needs no DAX.

## 3. Adding up from the top: Pareto and ABC classes

The warehouse wants to know which products deserve frequent counting. The usual method: sort by revenue, add up from the top, and cut at 80% and 95%.

![Cumulative revenue of 60 products](/lessons/pbii-customer-product/pareto.svg)

Many people assume that 20% of the products make 80% of the revenue. At UrbanCart it takes 35 of 60 products, or 58%. The 80/20 rule tells you what to look for; it is not a law. Calculate it on your own data before you quote it.

In DAX, "adding up from the top" means: take every row that sells **as much or more** than the current one. With categories:

```dax
Cumulative % =
VAR ThisRevenue = [Revenue]
VAR Categories =
    ADDCOLUMNS ( ALL ( dim_product[category] ), "@Revenue", [Revenue] )
RETURN
    DIVIDE (
        SUMX ( FILTER ( Categories, [@Revenue] >= ThisRevenue ), [@Revenue] ),
        SUMX ( Categories, [@Revenue] )
    )
```

`ADDCOLUMNS` builds a temporary table of five categories with their revenue. On the Fashion row, `FILTER` keeps Electronics, Home & Kitchen and Fashion itself, so the result is 71.0%. The `@` in the column name is only a convention that marks a temporary column.

When the temporary table needs columns from several tables, use `SUMMARIZE`. The next formula counts the pairs of customer and category, then divides by the number of customers. In 2025 a customer bought from 2.3 categories on average:

```dax
Categories per Customer =
DIVIDE (
    COUNTROWS (
        SUMMARIZE ( fact_orders, fact_orders[customer_id], dim_product[category] )
    ),
    DISTINCTCOUNT ( fact_orders[customer_id] )
)
```

## 4. New, kept and lost customers

400 customers bought in 2024 and 443 in 2025. It looks like a gain of 43. Put the two lists side by side and the story changes:

![The customer lists of two years](/lessons/pbii-customer-product/kept-lost.svg)

UrbanCart gained 102 customers and lost 59. These are two separate jobs, often for two separate teams.

DAX compares lists with two functions:

- `INTERSECT ( A, B )` keeps those who are in both A and B.
- `EXCEPT ( A, B )` keeps those who are in A but not in B. Swap A and B and you get a different answer.

Last year's list comes from `CALCULATETABLE`, which is `CALCULATE` for tables. Remember to filter Completed orders in **both** lists. Otherwise someone who ordered and cancelled counts as a buyer.

"New customer" needs a more careful definition. In March 2025, 95 customers bought something. Compared with February alone, 74 of them look new, but most are regulars who skipped a month. Compared with the whole history, only 13 were buying for the first time.

> [!WARNING] Do not count lost customers before the period is over
>
> The data ends in June 2026. Compare the list of 2026 with the full year 2025, and hundreds of customers are called "lost" although they have simply not bought in the first half of the year.

## 5. Putting customers into groups

To use customer groups on an axis or in a slicer you need a **calculated column**, because a measure cannot go there. The best-known grouping is RFM: how recently (Recency), how often (Frequency) and how much (Monetary) someone bought.

With the first two, as of 30 June 2026:

| Group | Condition | Customers | Revenue |
|---|---|---|---|
| Loyal | 5 orders or more, last one within 120 days | 144 | 1,374,927,100 |
| At risk | 5 orders or more, last one longer ago | 151 | 1,580,884,150 |
| Occasional | fewer than 5 orders | 253 | 593,454,900 |
| No order | never bought | 52 | |

The At risk group has brought in the most money so far, and it has gone quiet. That is the list to call first.

Another grouping is the **cohort**: the quarter in which a customer first bought. Comparing cohorts tells you whether later customers return as often as early ones. Just give every cohort the same amount of time, such as 90 days from the first order.

A calculated column is only updated by a refresh and does not react to slicers. If readers need to change the 120 days inside the report, write a measure.

> [!TRY]
>
> A colleague wrote this formula to count the new customers of each month. Every number is suspiciously high. Why?
>
> ```dax
> New Customers =
> COUNTROWS (
>     EXCEPT (
>         VALUES ( fact_orders[customer_id] ),
>         CALCULATETABLE (
>             VALUES ( fact_orders[customer_id] ),
>             PREVIOUSMONTH ( dim_date[date] )
>         )
>     )
> )
> ```

> [!ANSWER]
>
> The formula only removes people who bought in the **previous month**. A customer who bought in January, skipped February and came back in March still counts as new.
>
> The second list has to contain everyone who bought before the month in question:
>
> ```dax
> New Customers =
> VAR MonthStart = MIN ( dim_date[date] )
> RETURN
>     COUNTROWS (
>         EXCEPT (
>             VALUES ( fact_orders[customer_id] ),
>             CALCULATETABLE (
>                 VALUES ( fact_orders[customer_id] ),
>                 ALL ( dim_date ),
>                 dim_date[date] < MonthStart
>             )
>         )
>     )
> ```
>
> This version counts orders of every status. In the exercise you also have to limit it to Completed orders.

## In short

Ranks, top N and cumulative shares all start with "compared with whom?", and the answer is `ALL`, `ALLSELECTED` or `VALUES`. `TOPN` returns a table that you use as a filter. `INTERSECT` and `EXCEPT` match two lists of customers. A group that belongs on an axis or in a slicer has to be a column.
