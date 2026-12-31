# Advanced Power Query

Finance sends UrbanCart the 2026 target file: three rows for three regions, twelve columns for twelve months. It looks tidy in Excel, yet Power BI cannot draw a single chart by month from it, because "month" lives in the column names and not in the data.

In Fundamentals you cleaned individual cells. This lesson is about the **shape** of a table: when to turn columns into rows, when to do the opposite, and how to combine two tables without inflating the totals.

## 1. Unpivot: move the month from the header into the data

A table made for analysis has one event per row and one attribute per column. **Unpivot** keeps the `region` column and gives every month cell a row of its own.

![Unpivot turns month columns into rows](/lessons/pbii-power-query/unpivot.svg)

Three rows with twelve month columns become 36 rows. The total target must be the same before and after: 1,544,000,000 VND. This is the quickest check for any unpivot.

Power Query offers two similar commands:

| Command | Columns you select | When the file gains a new month |
|---|---|---|
| Unpivot Only Selected Columns | The month columns | The new month is left out and stays a column |
| Unpivot Other Columns | The columns to **keep**, such as `region` | The new month is unpivoted too |

For a file that arrives regularly, choose *Unpivot Other Columns*. The columns you keep are usually stable, while the month columns change. In the exercises on this site, *Unpivot Columns* unpivots only the columns you select.

An empty cell produces no row after an unpivot. If empty means 0, replace it with 0 first.

## 2. Files made for printing

The warehouse team sends a stock report that was laid out to look nice:

| warehouse | category | jan |
|---|---|---|
| Binh Duong | Electronics | 298 |
| | Home & Kitchen | 488 |
| | … | … |
| | Total | 2,161 |

Three things need work, and the order of the steps matters:

1. **Fill Down** `warehouse`, so that every row knows its warehouse.
2. **Filter out the `Total` rows**. If you forget, January adds up to 13,252 instead of 6,626, exactly double.
3. **Unpivot** the month columns.

Fill Down has to run while the data is still in its original order. If you sort or filter first, an empty cell may receive the name of another warehouse.

> [!WARNING] Doubled, without an error
>
> Total rows mixed into the data do not raise an error in Power Query. The figure is simply twice as high. Whenever a file comes from Excel, look at the distinct values of the category column and search for `Total` or empty cells.

## 3. Group By before you merge

`refunds` holds 240 payments for 163 orders, because the bank splits some refunds in two. The auditors want the refund rate as a share of what was sold. If you merge `refunds` straight into `fact_orders`, orders with two payments bring their sales amount twice.

![Group before you merge](/lessons/pbii-power-query/group-first.svg)

Over the whole dataset the error is large:

| Method | Sold | Refunded | Rate |
|---|---|---|---|
| Merge straight away | 217,079,850 | 114,634,000 | 52.8% |
| Group By `order_id`, then merge | 141,926,250 | 114,634,000 | 80.8% |

The refunded amount is right in both rows, only the denominator is inflated. So before a merge, ask: **what does one row of each table stand for?** Here one side holds payments and the other holds orders. Bring both to the same level of detail, then combine them.

*Group By* in *Advanced* mode calculates several columns at once. A customer profile is a good example: group by `customer_id`, then take the number of orders (Count Rows), the first purchase (Min of `order_date`), the latest one (Max) and the total spent (Sum).

## 4. Pivot: the other direction

Sometimes the reader needs a wide table to paste into an email, for instance one row per channel and one column per order status. **Pivot Column** uses the values of a column as new column names:

| channel | Completed | Cancelled | Returned |
|---|---|---|---|
| App | 248 | 21 | 13 |
| Social | 49 | 5 | 3 |

Clean the text before you pivot. In the export, `status` has 11 spellings for three statuses, such as `COMPLETED` and `Completed ` (with a trailing space). Pivoting right away would give you 11 columns.

A pivoted table is for reading. In a Power BI model, keep the table long and let the visual do the pivoting.

## 5. Find what is missing

A merge does more than add columns. **Left Anti** returns the rows of the first table that have *no* match in the second.

![The Merge dialog with six join kinds](/pbi/pq-join-kinds.webp)

Join `dim_customer` to the 2026 orders with Left Anti and you get the customers who have not bought anything this year. There is nothing to expand afterwards, because the second table has nothing to offer.

| Question | Join kind |
|---|---|
| Add product details to orders | Left Outer |
| Which customers have not bought this year? | Left Anti |
| Only customers who did buy | Inner |

> [!TRY]
>
> A colleague sends a survey file: a `customer_id` column, then `q1`, `q2`, `q3` with scores from 1 to 5. There are 200 customers, and 30 of them left `q3` empty. You select `customer_id` and click *Unpivot Other Columns*. How many rows do you get?

> [!ANSWER]
>
> 570 rows. 200 customers × 3 questions is 600, minus the 30 empty cells that produce no row.
>
> The average score of `q3` is then divided by the 170 people who answered, which is what you want. Replacing the empty cells with 0 before the unpivot would pull the average down for no good reason.

## In short

If months, years or regions sit in the column names, unpivot. Remove total rows before loading. Bring two tables to the same level of detail before merging. After every step that changes the shape, compare the total and the row count with the original table.
