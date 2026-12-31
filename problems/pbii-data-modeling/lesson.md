# Advanced Data Modeling

Every month the finance director asks UrbanCart the same question: "Did we reach the target?" Revenue sits in `fact_orders`, one row per order. Targets sit in `fact_target`, one row per month and region. The two tables have different levels of detail, and neither is a dimension of the other.

A star schema with one fact table was enough for Fundamentals. This lesson covers the four situations that usually come next: two fact tables, two date columns, a many-to-many relationship and prices that change over time.

## 1. Two fact tables meet at a dimension

Do not connect `fact_orders` to `fact_target` directly. Both connect to `dim_date`, and a filter on the month travels down to both.

![Two fact tables that share dim_date](/lessons/pbii-data-modeling/two-facts.svg)

The measures stay short:

```dax
Target = SUM ( fact_target[target_amount] )

Achievement % = DIVIDE ( [Revenue], [Target] )
```

Mind the level of detail. `fact_target` has a single date standing for each month. Put days on the axis and the entire January target lands on 1 January, with 30 empty days after it. A report with monthly targets should not go below the month.

### When there is no relationship: TREATAS

The *region* is harder. `dim_customer[region]` repeats for many customers, so it cannot be the "one" side of a relationship. Put `region` on the rows and every region shows the target of the whole company. `TREATAS` takes the values currently filtered in one column and applies them to another, as if a relationship existed:

```dax
Target by Region =
CALCULATE (
    SUM ( fact_target[target_amount] ),
    TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] )
)
```

The region `Unknown` has revenue and no target, so its Target cell is blank. That is the correct result.

If many reports need the region, a `dim_region` table with one row per region is the more durable solution. `TREATAS` helps when you cannot change the model yet.

## 2. Two date columns, one Date table

Sales counts revenue by order date, Logistics by ship date. Between two tables only **one** relationship can be active at a time. The second one, `ship_date` → `date`, still exists but is inactive, drawn as a dashed line. A measure that needs it switches it on:

```dax
Shipped Revenue =
CALCULATE (
    [Revenue],
    USERELATIONSHIP ( fact_orders[ship_date], dim_date[date] )
)
```

In December 2025 revenue by order date is 156,540,900 and by ship date 148,138,650. Of the December orders, 21,575,500 VND was not shipped until January 2026. Both figures are right, so the name of the measure has to say which date it uses.

## 3. Many-to-many and the bridge table

A customer can carry several tags, such as `Newsletter` and `Loyalty Club`, and a tag belongs to many customers. This needs a table in between, with one row per customer–tag pair.

![The filter stops at the bridge table](/lessons/pbii-data-modeling/bridge.svg)

When you select `Newsletter`, the filter reaches the bridge and stops, because relationships only filter from the one side to the many side. Every tag then shows the revenue of the whole company. Put the bridge table inside `CALCULATE` to carry the filter on:

```dax
Tagged Revenue = CALCULATE ( [Revenue], bridge_customer_tag )
```

A customer with two tags is part of both rows, so the four rows do not add up to total revenue:

| Tag | Share of revenue |
|---|---|
| Newsletter | 41.2% |
| Loyalty Club | 32.8% |
| Student | 14.0% |
| Corporate Gift | 11.6% |

These shares happen to add up to 99.6%, which looks almost complete. It is a coincidence: 155 customers are counted more than once, and 173 customers without a tag are not counted at all. Do not draw a pie chart from this table.

> [!WARNING] Be careful with bidirectional filters
>
> Setting *Cross filter direction* to *Both* also gets the filter across the bridge. But it affects every measure, can slow the model down and can create conflicting filter paths. Keeping it inside the one measure that needs it, with `CALCULATE` or `CROSSFILTER`, is easier to control.

## 4. Costs that change over time

`dim_product` stores only the current cost. Use it for orders from 2024 and you are measuring past profit with today's price.

![Three versions of one product cost](/lessons/pbii-data-modeling/cost-history.svg)

The table `cost_history` keeps each cost on its own row, with `valid_from` and `valid_to`. This is known as a **slowly changing dimension, type 2**. For each order, find the row that was valid on the order date:

```dax
fact_orders[cost_at_order] =
VAR ThisProduct = fact_orders[product_id]
VAR ThisDate = fact_orders[order_date]
RETURN
    fact_orders[quantity]
        * MAXX (
            FILTER (
                cost_history,
                cost_history[product_id] = ThisProduct
                    && cost_history[valid_from] <= ThisDate
                    && cost_history[valid_to] >= ThisDate
            ),
            cost_history[unit_cost]
        )
```

Each order matches exactly one row, so `MAXX` is only a way to read that value. The margin of Electronics is 34.7% with the cost at order time and 29.3% with the current cost. A gap of 5.4 percentage points is enough to change a pricing decision.

> [!TRY]
>
> The table `fact_budget` holds a budget per month and `category`. You put `dim_product[category]` on the rows, and `Budget = SUM ( fact_budget[amount] )` shows the same number everywhere. Why, and how do you fix it without changing the model?

> [!ANSWER]
>
> `fact_budget` has no relationship with `dim_product`, because `category` repeats for many products. The filter of the row never reaches the budget table.
>
> ```dax
> Budget =
> CALCULATE (
>     SUM ( fact_budget[amount] ),
>     TREATAS ( VALUES ( dim_product[category] ), fact_budget[category] )
> )
> ```

## In short

Fact tables talk to each other through shared dimensions. `USERELATIONSHIP` switches on an inactive relationship, `TREATAS` stands in for a relationship you cannot create, and a bridge table handles many-to-many. When every row shows the same number, start by tracing the path of the filter through the model.
