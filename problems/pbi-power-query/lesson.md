# Data preparation with Power Query

UrbanCart's sales system exports a table called `orders_raw` with 2,461 rows. A careful count finds only 2,431 orders, because the export job ran twice on some days. If you load it straight into the model, revenue is overstated and no visual reports an error.

In this lesson you learn to spot problems like this before changing anything, choose the right treatment for each kind of error, put the steps in the right order, and use row counts to prove that nothing was added or lost.

## How does Power Query work?

Power Query does what is usually called **ETL**: it extracts data from a source, transforms it and loads it into the model. Each action is recorded as an *applied step*, and the whole chain runs again at every refresh.

![Power Query Editor: query list, data preview and Applied steps](/pbi/pq-editor.webp)

The source data is never changed; you are only describing how to transform it. Anyone who opens the file can read the list of steps, so give them meaningful names that explain what happened to the data.

With sources such as SQL Server, Power Query can also push filtering and column selection back to the database, which is called **query folding**. Putting those steps first greatly reduces the amount of data to load.

## Look at the data before changing it

In the View tab, turn on *Column quality*, *Column distribution* and *Column profile*. They help you judge the data on five criteria:

| Dimension | Question | Signal at UrbanCart |
|---|---|---|
| Completeness | Are values missing? | `city` is empty for 16 customers |
| Uniqueness | Do keys repeat? | 30 repeated order rows |
| Validity | Right type and range? | Dates imported as text |
| Consistency | One spelling per entity? | 12 variants of `status` for 3 states |
| Accuracy | Does it match the source system? | Reconcile row counts and totals |

![Column quality on customers_raw: city is 3% Empty](/pbi/pq-quality.webp)

One detail is easy to miss: by default Power Query only looks at the first 1,000 rows. Click the text in the bottom left corner and choose *based on entire data set* before drawing conclusions.

## An empty cell is not always an error

Before you replace or delete an empty cell, find out why it is empty. The three columns below all contain nulls, yet each needs a different treatment:

| Column | Why it is empty | Treatment |
|---|---|---|
| `discount_pct` | The order had no promotion | Replace with `0` |
| `ship_date` | The order was cancelled, never shipped | Keep the null |
| `city` | The customer did not declare it | Set `Unknown` so it stays visible in reports |

![Orders with an empty discount_pct](/pbi/pq-missing.webp)

The most dangerous option is deleting a whole row because one column is empty. You would lose the real revenue of that order.

## Declare the right data types

A CSV file only contains text, so check two things after connecting. First, has the header row become the column names? If not, use *Use First Row as Headers*. Second, does each column have the right type: numbers to add, dates to filter by time, and customer codes as text so that leading zeros survive.

![The data type menu, including Using locale](/pbi/pq-types.webp)

Date columns need the most care. In Vietnam `03/04/2025` means 3 April, while a computer with US settings reads 4 March. No error appears, because both are valid dates. For such a column choose *Using locale…* and declare the original format of the file. The result is then the same on every machine.

## Remove duplicates

*Remove duplicates* only considers the columns you have selected, so the wrong selection deletes the wrong data.

![Deduplicated on customer_id alone: one order left per customer](/pbi/pq-one-per-customer.webp)

Take these three rows:

| order_id | customer_id | sales_amount |
|---|---|---|
| 501 | C07 | 250,000 |
| 501 | C07 | 250,000 |
| 502 | C07 | 400,000 |

If you select every column, Power Query removes one copy of order 501 and the total is 650,000, which is correct. If you select only `customer_id`, a single row of 250,000 remains and order 502 disappears. For `orders_raw`, select every column so that only identical rows are removed. Deduplicate on `order_id` alone only when you know which record to keep.

## Standardise text

Power Query distinguishes case and spaces, so `completed`, ` Completed` and `COMPLETED` are three different groups.

![One status split into many groups](/pbi/pq-status.webp)

A safe order is *Trim* to remove spaces at both ends, then *Capitalize Each Word* to unify the case, then *Replace Values* to reach the standard name, and filtering last.

When you replace `HCM` with `Ho Chi Minh City`, remember to turn on *Match entire cell contents*. Otherwise `TP HCM` becomes `TP Ho Chi Minh City`.

## Split a column and add new ones

*Split Column* breaks one column into several at a delimiter, and you choose where. For the name `Tran Thi Lan`, *Left-most delimiter* splits at the first space and gives `Tran` and `Thi Lan`. *Each occurrence* splits at every space and gives three columns. *Trim* before you split, because an extra leading space creates an empty family name.

*Custom Column* calculates a new value from existing columns, for example `[quantity] * [unit_price]`. *Conditional Column* assigns groups based on conditions.

![Conditional column for price_band with its two conditions in the wrong order](/pbi/pq-conditional.webp)

The conditions of a conditional column are checked from top to bottom and stop at the first one that is true. In the picture, a product priced at 300,000 already satisfies `< 2,000,000`, so it lands in Mid-range and the Budget group never appears. To fix it, put the smallest threshold first.

## Combine tables with Append and Merge

| Operation | SQL equivalent | Effect | Example |
|---|---|---|---|
| Append | `UNION ALL` | Adds rows | Add `orders_2025_q4` to `orders_raw` |
| Merge | `JOIN` | Adds columns | Bring `category` from `products` |

![The Merge dialog and its six join kinds](/pbi/pq-join-kinds.webp)

You will use two of the six join kinds most of the time. Left outer keeps every row of the first table, which suits adding information to orders. Left anti returns the rows without a match, which is handy for finding orders that point to a product that does not exist.

The biggest risk in a merge is a repeated key in the second table. Say order 501, worth 250,000, contains product P3, and `products` lists P3 twice. After the merge, order 501 sits on two rows and the total becomes 500,000. This is called **fan-out**. To avoid this, check the key's *Column distribution* in the second table before merging: distinct must equal unique.

## Reconcile row counts before loading

| Step | Rows |
|---|---|
| `orders_raw` | 2,461 |
| After deduplication | 2,431 |
| Append `orders_2025_q4` (533) | 2,964 |
| `fact_orders` in the model | 2,964 |

Keep this table in your handover document. When someone doubts the figures, it is the easiest evidence to understand.

> [!TRY]
>
> The `status` column has three spellings: `" completed"`, `"COMPLETED"` and `"Completed"`. You only need completed orders and have three steps: Filter, Capitalize Each Word, Trim. Which order should they go in, and what happens if you filter `Completed` first?

> [!ANSWER]
>
> The right order is Trim, then Capitalize Each Word, and Filter last.
>
> If you filter first, Power Query keeps only the rows spelled exactly `Completed` and drops the other two spellings. There is no error message, revenue is simply lower than it should be. You can detect it by comparing the row counts before and after the filter.

## In short

Look at the whole dataset before changing it, and learn why a cell is empty before you replace or delete it. Standardise text first, then filter and combine. Append makes a table longer, Merge makes it wider, and after every merge you should check the row count again.
