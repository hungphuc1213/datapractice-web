# Performance and Security

On Monday morning three regional managers open the UrbanCart report. The first page spins for 20 seconds. When the numbers finally appear, the manager of the North can also see the bonuses of the South.

The two problems have nothing to do with each other, but they tend to be discovered at the same moment: after publishing. This lesson helps you check both before that.

## 1. Measure before you change anything

Do not guess which visual is slow. Go to **View > Performance Analyzer**, click **Start recording** and then **Refresh visuals**. You get three numbers for each visual:

| Line | Meaning | If this number is large |
|---|---|---|
| DAX query | time the model needs for the result | improve the measure or the model |
| Visual display | time to draw it on the screen | show fewer points or rows |
| Other | time spent waiting for other visuals | put fewer visuals on the page |

Many pages are slow simply because they hold 25 visuals. In that case better DAX hardly helps.

Measure several times before you decide. The first run is often slower because nothing is cached yet.

## 2. A smaller model

Power BI stores data **column** by column and compresses a column very well when it has few different values. What counts is therefore less the number of rows than the number of different values in a column.

![Number of different values in each column](/lessons/pbii-performance-security/cardinality.svg)

This gives you three things to do first:

1. **Remove unused columns.** `order_id` is often the most expensive column, because every row has its own value. If the report never shows order numbers and `COUNTROWS` is enough for counting, drop it in Power Query.
2. **Split date and time.** A column with hours, minutes and seconds can hold up to 31.5 million different values in a year. Split it, and 365 days and 86,400 seconds are left. If nobody looks at hours, drop the time altogether.
3. **Turn off Auto date/time** under File > Options > Data Load. While it is on, Power BI quietly creates a hidden date table for **every** date column.

## 3. Faster measures

Three habits take care of most slow measures.

**Calculate once, use it often.** If a formula calls `[Revenue]` three times, store it in a variable:

```dax
Margin % =
VAR Sales = [Revenue]
VAR Cost =
    CALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = "Completed" )
RETURN
    DIVIDE ( Sales - Cost, Sales )
```

**Filter columns, not whole tables.** `FILTER ( fact_orders, … )` walks through every row with all its columns. A plain condition only has to read the one column:

```dax
Large Quantity Orders =
CALCULATE (
    COUNTROWS ( fact_orders ),
    fact_orders[quantity] >= 3
)
```

The two do not always return the same number. A plain condition **replaces** an existing filter on `quantity`, while `FILTER` keeps it. Add `KEEPFILTERS` if readers can filter that very column.

**Do not call a calculation for every row of a fact table.** The next formula works out the customer's average again for each order. That is 3,659 times, although only 555 customers have ever ordered:

```dax
Large Orders =
COUNTROWS (
    FILTER (
        fact_orders,
        fact_orders[sales_amount]
            > 2 * CALCULATE (
                AVERAGE ( fact_orders[sales_amount] ),
                ALLEXCEPT ( fact_orders, fact_orders[customer_id] )
            )
    )
)
```

If this average does not have to react to slicers, store it as a column of `dim_customer`. The model gets slightly bigger and the report much lighter. On the other hand, anything that must follow the reader's choices has to be a measure.

> [!WARNING] Compare the numbers after every change
>
> A fast measure that is wrong is worse than a slow one. Put the old and the new version side by side in a table and check every row and the Total before you delete the old one. This site only grades the numbers. Speed is something you measure yourself with Performance Analyzer.

## 4. Row-level security: who may see which rows

Hiding a page or presetting a slicer is not security, because readers can reach the data in other ways, for example with Export data. **Row-level security (RLS)** filters the data inside the model, before it reaches the reader.

**Static RLS** uses one role per region. Go to **Modeling > Manage roles**, create the role "North" and write a condition on `dim_customer`:

```dax
[region] = "North"
```

This is easy to understand and hard to maintain. 30 regions need 30 roles, and every change of manager means another edit.

**Dynamic RLS** needs a single role. Who may see what is written in the table `user_access`, and `USERPRINCIPALNAME ()` returns the e-mail address of the person who is signed in:

```dax
[region]
    IN CALCULATETABLE (
        VALUES ( user_access[region] ),
        user_access[email] = USERPRINCIPALNAME ()
    )
```

![In dynamic RLS the filter travels from the e-mail to the orders](/lessons/pbii-performance-security/rls.svg)

A new manager now means changing one row of data. Because this table decides who sees what, check it as carefully as your figures:

| email | Regions | Share of 2025 revenue they can see |
|---|---|---|
| an.nguyen | all four | 100.0% |
| quang.le | North, South | 72.4% |
| lan.pham | North | 37.4% |
| thu.ho | South | 35.0% |
| minh.do | Central | 24.9% |

The region Unknown has 41.7 million, and only one person can see it. When the managers add up their numbers and miss the company total, this is why.

Before you publish, take all three steps:

1. **Modeling > View as**: choose the role and enter the e-mail addresses of several people, including one who is **not** in the table. That person must see nothing.
2. After publishing, open **Security** on the semantic model in the Power BI Service and assign people to the role.
3. Check the permissions in the workspace. RLS only applies to people with the **Viewer** role. Admins, Members and Contributors still see all the data.

Someone who belongs to two roles sees everything that either role allows, not just what both have in common.

## 5. Incremental refresh

Every night UrbanCart reloads all orders since 2024, although old orders hardly ever change. **Incremental refresh** splits the table by time and only reloads the recent part:

1. In Power Query, create two Date/Time parameters called `RangeStart` and `RangeEnd`. The names must be spelled exactly like this.
2. Filter the date column: greater than **or equal to** `RangeStart` and **less than** `RangeEnd`. Only one side may include "equal", otherwise orders right on the boundary are loaded twice.
3. Right-click the table, choose **Incremental refresh** and set, for example: keep 3 years, reload the last 10 days.

The first refresh in the Service still takes long because it loads everything. After that it gets fast. Choose enough days to catch late changes. If customers may return goods within 30 days and you only reload 10, late returns will never show up.

The feature needs a source that can do the filtering for you, such as SQL Server or PostgreSQL. With Excel or CSV files there is next to nothing to gain.

> [!TRY]
>
> You set up dynamic RLS, and View as shows the right result. After publishing, a regional manager reports that they still see all four regions. What do you check first?

> [!ANSWER]
>
> Check their role in the **workspace**. Most likely they are a Member or Contributor, and RLS does not apply to those roles. Make them a Viewer, or share the report through an app instead of giving them access to the workspace.
>
> If they are a Viewer already, see whether `user_access` lists their address with all four regions, and whether they also belong to a second, wider role.

## In short

Measure with Performance Analyzer, then change things. Drop unused columns, reduce the number of different values, and do not calculate the same thing again for every row. As for security, a slicer is not a lock. Use RLS, test it with someone who has no access, and remember that it only applies to Viewers.
