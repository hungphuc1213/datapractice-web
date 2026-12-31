# Iterators & Context Transition

UrbanCart pays each category manager 2% of the revenue above 100 million. The report shows five correct bonuses, but the Total row says 28.6 million while adding them by hand gives 20.6 million. Payroll sends the file back. No formula contains a syntax error; the Total row simply answers a different question.

This lesson explains the two mechanisms behind that situation: **iterators** (functions that go through rows one by one) and **context transition** (how a row becomes a filter).

## 1. Iterators: calculate per row, then combine

Functions ending in X, such as `SUMX`, `AVERAGEX` and `MAXX`, take two things: a table, and a calculation for each row of that table.

```dax
Gross Sales =
SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )
```

The function visits every order, multiplies quantity by price and adds up the results. `SUM ( quantity ) * SUM ( unit_price )` gives a meaningless number, because it multiplies one total by another.

Choosing the table means choosing the **level of detail**. Take Beauty in 2025:

| Formula | Question it answers | Result |
|---|---|---|
| `AVERAGEX ( fact_orders, fact_orders[sales_amount] )` on completed orders | How much is an average order? | 638,494 |
| `AVERAGEX ( VALUES ( dim_date[month] ), [Revenue] )` | How much is an average month? | 19,261,250 |

Same function, different table, and results that differ by a factor of 30.

## 2. Context transition: when a row becomes a filter

In `AVERAGEX ( VALUES ( dim_date[month] ), … )` the function goes through 12 months. While it stands on March, does the inner calculation see only March? That depends on how you write it.

![A measure sees the current row](/lessons/pbii-context-transition/transition.svg)

Standing on a row (row context) does not filter anything by itself. A plain `SUM` still adds up the whole year, every time. `CALCULATE` takes the values of the current row and turns them into filters. This conversion is called **context transition**.

Whenever you call a measure, DAX wraps it in `CALCULATE` for you. So these two versions return the same result:

```dax
Best Month Revenue = MAXX ( VALUES ( dim_date[month] ), [Revenue] )

Best Month Revenue =
MAXX (
    VALUES ( dim_date[month] ),
    CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = "Completed" )
)
```

An easy rule: inside an iterator, call an existing measure. If you have to write an aggregation directly, do not forget `CALCULATE`.

> [!WARNING] A variable does not change per row
>
> A `VAR` is calculated once, at the place where it is declared. If you write `VAR R = [Revenue]` outside `AVERAGEX` and use `R` inside, every month receives the same number. To get a value per row, declare the variable inside the iterator.

## 3. The Total row is not a sum

The Total row of a visual does not add up the rows above it. It calculates the measure again, this time without a category filter.

![Two ways to calculate the total of a bonus](/lessons/pbii-context-transition/bonus-total.svg)

For `Revenue` both ways give the same result, so nobody notices. A bonus with a threshold of 100 million is different: the formula subtracts the threshold once from the revenue of the whole company. The fix is to ask DAX to calculate per category and then add up:

```dax
Bonus =
SUMX (
    VALUES ( dim_product[category] ),
    MAX ( [Revenue] - 100000000, 0 ) * 0.02
)
```

On the Beauty row, `VALUES` returns one category and nothing changes. On the Total row it returns five, and `SUMX` adds five bonuses.

A total does not always have to equal the sum of its rows. Percentages and distinct customer counts cannot be added. Before you fix a total, ask the reader which question it should answer.

## 4. Weighted averages

Finance asks how much discount UrbanCart really gives. `AVERAGE` of `discount_pct` treats an order of 200,000 like one of 20 million. The right way is total discount divided by total value before discount:

```dax
Weighted Discount % =
DIVIDE (
    SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] * fact_orders[discount_pct] / 100 ),
    SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )
)
```

For Electronics the simple average is 5.6% and the weighted one 5.0%: large orders get smaller discounts. For Home & Kitchen it is the other way round, 5.7% against 6.0%.

## 5. KEEPFILTERS: add a filter instead of replacing one

A filter inside `CALCULATE` **replaces** an existing filter on the same column. Suppose a column should show only the 2026 revenue of Electronics and Fashion:

| category | Plain `IN { … }` | With `KEEPFILTERS` |
|---|---|---|
| Beauty | 337,383,750 | |
| Electronics | 337,383,750 | 240,398,500 |
| Fashion | 337,383,750 | 96,985,250 |
| Total | 337,383,750 | 337,383,750 |

In the middle column, the category of the row is replaced by the list of two, so all rows look the same. `KEEPFILTERS` keeps both conditions and takes the overlap. Beauty is not on the list, so its cell is blank.

```dax
Focus Revenue =
CALCULATE (
    [Revenue],
    KEEPFILTERS ( dim_product[category] IN { "Electronics", "Fashion" } )
)
```

> [!TRY]
>
> You want to count the customers who spend more than average. The formula below always returns blank. What is wrong?
>
> ```dax
> Customers above Avg =
> COUNTROWS (
>     FILTER (
>         VALUES ( fact_orders[customer_id] ),
>         [Revenue] > [Avg Revenue per Customer]
>     )
> )
> ```

> [!ANSWER]
>
> Context transition applies to both measures. While `FILTER` stands on customer C0598, `[Avg Revenue per Customer]` is also calculated for C0598 only, so it equals that customer's revenue. No number is greater than itself.
>
> Calculate the average once, outside, and compare afterwards:
>
> ```dax
> Customers above Avg =
> VAR RegionAverage = [Avg Revenue per Customer]
> RETURN
>     COUNTROWS (
>         FILTER ( VALUES ( fact_orders[customer_id] ), [Revenue] > RegionAverage )
>     )
> ```
>
> In section 2 a variable outside the iterator was the mistake. Here it is the solution, because the average *must not* change from customer to customer.

## In short

An iterator calculates on each row of the table you give it, so choose the right level of detail. A measure inside an iterator is filtered by the current row, a plain `SUM` is not. The Total row is a new calculation. When it has to equal the sum of the rows, use `SUMX` over `VALUES`.
