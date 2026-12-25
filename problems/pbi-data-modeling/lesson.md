# Dimensional modeling

A regional director opens the report and sees Central, North and South all at exactly 3,235,677,000 VND. The `SUM` formula is fine. The `region` column comes from a table that is not connected to the orders table, so the region filter has no path to reach the orders.

![Every region shows the same revenue: a classic modeling symptom](/pbi/same-total.webp)

Dimensional modeling is a way of organising tables so that filters always take the right path. After this lesson you can design a star schema, explain what each relationship does, and diagnose a model just from what a report shows.

## Start with the grain

The **grain** is the meaning of one row in a fact table. At UrbanCart, one row of `fact_orders` is one order of one product.

![fact_orders: one row per order](/pbi/table-fact.webp)

The grain decides how to count and add correctly. Suppose Mai buys a shirt, a hat and a bag in a single order. Depending on the design, this purchase takes one row or three:

| Grain | Rows | `COUNTROWS` | Correct count of orders |
|---|---|---|---|
| One row = one order | 1 | 1 | 1 |
| One row = one product in an order | 3 | 3 | `DISTINCTCOUNT(order_id)` = 1 |

The same `COUNTROWS` formula is right in the first table and wrong in the second. So before anything else, write the grain as one sentence, and never mix two grains in one table.

## Fact and dimension

| | Fact | Dimension |
|---|---|---|
| Role | Records business events | Describes context: who, what, where, when |
| Content | Foreign keys and measures | Primary key and attributes |
| Shape | Long, narrow, always growing | Short, wide, slowly changing |
| Used to | Calculate | Filter and group |
| UrbanCart | `fact_orders` | `dim_customer`, `dim_product`, `dim_channel`, `dim_date` |

## Star schema

![UrbanCart's star schema](/pbi/model.webp)

In a star schema the fact table sits in the middle and each dimension is exactly one relationship away. Compared with putting everything in one flat table, it compresses better because repeated attributes live in small tables, filters behave predictably and DAX stays shorter. You can also reuse dimensions: the same `dim_date` serves the orders table now and a targets table later.

If you split `dim_product` further into category and brand tables, you get a **snowflake schema**. In Power BI it is usually better to merge them back for simplicity.

## Relationships and filter direction

![One-to-many relationship from dim_customer to fact_orders](/pbi/relationship.webp)

The symbols at each end of the line show the **cardinality** of the relationship. The `1` side is on the dimension, where the key must be unique and never empty. The `*` (many) side is on the fact table, where the key may repeat. The arrow shows which way the filter travels.

Follow one filter. A reader picks `South` in `dim_customer[region]`, leaving two customers, C02 and C05. The filter travels along the relationship to `fact_orders` and keeps only their orders, then `SUM ( fact_orders[sales_amount] )` adds what remains. Without the relationship, the filter stops at the customer table and every region shows the company total, as in the opening story.

Keep the cross-filter direction on *Single*. *Both* can create overlapping filter paths and slow the model down. And when Power BI suggests a many-to-many relationship, the usual cause is a repeated key in the dimension or a dimension that is missing from the model.

## A separate Date table

`dim_date` has 731 rows, one for each day of 2024-2025, including days without orders.

![dim_date: one row per day](/pbi/table-date.webp)

For time comparisons to work, this table must cover full years with no missing day. Use *Mark as date table* on the `date` column, then turn off *Auto date/time* so that Power BI does not create a hidden date table for every date column.

A Date table usually has extra columns for grouping, such as year, quarter and month. Create them as calculated columns; the formula is evaluated once for each row:

```dax
dim_date[month] = MONTH ( dim_date[date] )
dim_date[month_name] = FORMAT ( dim_date[date], "mmm" )
dim_date[month_label] = "Month " & MONTH ( dim_date[date] )
```

`YEAR` and `QUARTER` work the same way, and `&` joins two pieces of text.

A common mistake is months sorted alphabetically, which destroys the trend:

![Months in alphabetical order](/pbi/months.webp)

To fix it, select the `month_name` column, click *Sort by column* and choose `month`.

## Keep the Unknown group

Customers who did not give a city are assigned to the region `Unknown`, with revenue of 72,271,400 VND, about 2.2% of the total.

![Revenue by region with an Unknown row](/pbi/visual-110.webp)

Do not hide this row. With it the total always matches, and the data team can see how many records still need completing.

## Model review checklist

- The grain of each fact table is written as one sentence.
- Dimension keys are unique and not empty.
- Every relationship is one-to-many with single-direction filtering.
- No table is left unconnected by accident.
- Technical keys in the fact table are hidden from Report view.
- There is one marked Date table.

> [!TRY]
>
> What would you check first in each case?
>
> 1. Every category has the same revenue.
> 2. On the axis, April comes before January.
> 3. A chart by region has a row called *(Blank)*.

> [!ANSWER]
>
> 1. The relationship between `dim_product` and `fact_orders`, which may be missing or inactive.
> 2. `month_name` is being sorted as text. Use *Sort by column* with `month`.
> 3. The fact table has a `customer_id` that does not exist in `dim_customer`. Add that customer or an Unknown row.

## In short

When every row of a report shows the same number, check the relationships before you touch the DAX. Filter and group with dimensions, calculate on facts. A star schema with one-to-many, single-direction relationships is the setup to keep in almost every project.
