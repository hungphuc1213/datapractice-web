# Data Modeling Basics

After Power Query the data is clean but still spread over separate tables. **Data modeling** links them so that a filter on one table (a customer's region) reaches the numbers of another (the orders' sales). A good model keeps DAX simple, reports fast and numbers right. From this topic on, the problems use the clean UrbanCart star schema (see each problem's Data tab).

## Lesson 9. Fact and dimension tables

| | **Fact** | **Dimension** |
|---|---|---|
| Holds | Events / transactions with measures to add or count | Descriptions: who, what, where, when |
| Rows | Many, growing every day | Few, rarely changing |
| UrbanCart | `fact_orders`: one row per order | `dim_customer`, `dim_product`, `dim_channel`, `dim_date` |
| Typical columns | Foreign keys (`customer_id`...), measures (`quantity`, `sales_amount`) | Primary key (`customer_id`), attributes (`city`, `region`, `segment`) |

A **star schema** puts the fact table in the middle and the dimensions around it, each linked to the fact by one relationship. Power BI is optimized for this shape.

```
            dim_date
               |
dim_customer — fact_orders — dim_product
               |
           dim_channel
```

Why not one big flat table? It repeats the customer and product details on every order, grows heavier, is hard to update (renaming a category touches thousands of rows) and makes customer counts easy to get wrong.

> **[Screenshot to add]** The UrbanCart Model view with `fact_orders` and the 4 dimensions, laid out as a star.

## Lesson 10. Relationships

A relationship links **a dimension column** (each value once: the `1` side) to **a fact column** (values repeated: the `*` side). Power BI often creates relationships for columns with the same name; always check them in Model view.

| Property | Use | Meaning |
|---|---|---|
| **Cardinality** | One to many (1:\*) | One customer has many orders |
| **Cross filter direction** | Single | Filters flow from the dimension to the fact, not back |
| **Active** | Yes | Used by default |

Create one: in Model view, drag `customer_id` of `dim_customer` onto `customer_id` of `fact_orders`; or **Home → Manage relationships → New**.

**Filters follow the arrow.** With `dim_customer[region]` and the sum of `fact_orders[sales_amount]` in a table visual, each region row filters `dim_customer`, the filter flows through the relationship to `fact_orders`, and the sum only counts that region's orders.

**Symptom of a missing relationship:** every row of the visual shows **the same number** (the grand total), because the filter cannot reach the fact table.

> **[Screenshot to add]** The Edit relationship dialog between `dim_customer` and `fact_orders`: Cardinality = Many to one, Cross filter direction = Single.

## Lesson 11. The date table

`order_date` only holds days that have orders. To analyze by year, quarter and month and to use time intelligence (YTD, versus last year), Power BI needs a **date table** with every day, without gaps.

Create it with DAX (**Modeling → New table**):

```dax
dim_date = CALENDAR ( DATE ( 2024, 1, 1 ), DATE ( 2025, 12, 31 ) )
```

`CALENDAR` returns a `Date` column with every day from the first to the last, **both included**. Add columns (**Table tools → New column**):

```dax
Year = YEAR ( dim_date[Date] )
Quarter = "Q" & QUARTER ( dim_date[Date] )
Month = MONTH ( dim_date[Date] )
MonthName = FORMAT ( dim_date[Date], "mmm" )
```

Then:

1. **Table tools → Mark as date table** → column `Date`. Power BI checks the column has no duplicates, no blanks and no gaps.
2. In Model view, link `dim_date[Date]` (`1` side) to `fact_orders[order_date]` (`*` side).
3. From now on, filter and group time with `dim_date` columns, never `fact_orders[order_date]`.

In the web exercises `dim_date` is already created and marked as date table (column `date`). In problem pbi-111 it only has `date` and you add `year` and `quarter` as calculated columns.

> **[Screenshot to add]** The `dim_date` table in Table view with Year, Quarter, Month and MonthName.

## Lesson 12. Finish the model

- **Sort by column:** `MonthName` (Jan, Feb...) sorts alphabetically by default, so Apr comes first. Select `MonthName` → **Column tools → Sort by column → Month**.
- **Hide fields:** right-click the key columns of the fact table (`customer_id`, `product_id`, `channel_id`) → **Hide in report view**. Report readers filter with dimension columns only.
- **Number format:** select `sales_amount` → **Column tools → Format** → Whole number, thousands separator on.
- **Clear names:** `fact_` / `dim_` tables, readable measure names (`Total Revenue`), no cryptic abbreviations.

> **[Screenshot to add]** The finished Model view: the key columns of `fact_orders` hidden (crossed-out eye icon).
