# Get Data & Power Query

Real data is rarely clean: numbers stored as text, names in random case, one city spelled five ways, orders exported twice. **Power Query** is where you fix all of it *once*: every action is recorded as a step (Applied Steps) and replayed each time you click Refresh on new data. This topic uses the raw UrbanCart tables: `orders_raw`, `orders_2025_q4`, `customers_raw`, `products`.

## Lesson 4. Connect Excel and CSV files

*On the course website the **Source** step replaces Get data: the tables are already loaded, you pick the starting one.*

| Source | How to connect |
|---|---|
| CSV / TXT file | **Home → Get data → Text/CSV** |
| Excel file | **Home → Get data → Excel workbook**, then tick the sheets or tables in the **Navigator** |

After choosing a file, Power BI shows a preview with two buttons:

- **Load**: straight into the model. Only for data that is already clean.
- **Transform Data**: opens the Power Query Editor to clean first. The analyst's default.

In the Power Query Editor:

- **Queries** (left): one query per table.
- **Applied Steps** (right): the list of steps. Click a step to see the data at that point; click ✕ to delete it.
- For a CSV file, Power Query adds three steps by itself: *Source*, *Promoted Headers* (first row → column names) and *Changed Type* (guessed data types).

> **[Screenshot to add]** The Power Query Editor with `orders_raw.csv`: Queries, Applied Steps and the status bar `10 COLUMNS, 999+ ROWS` highlighted.

**Row counts:** Power Query previews 1,000 rows only, so the status bar says `999+ ROWS`. For the total: duplicate the query → **Transform → Count Rows**, or **Close & Apply** and look at the bottom of the Table view.

## Lesson 5. Data types and profiling

The icon left of a column name is its data type: `ABC` (Text), `123` (Whole Number), `1.2` (Decimal), a calendar (Date), `ABC/123` (Any: not decided). Wrong types are the number one source of errors: a numeric column stored as Text cannot be summed, a date stored as Text cannot be filtered by year.

Change a type with the icon in the column header. For dates written the Vietnamese way (`31/12/2025`), use **Using Locale...** and pick *Vietnamese (Vietnam)*.

**Profiling** shows the quality of each column (**View** tab):

| Option | Shows |
|---|---|
| **Column quality** | Share of *Valid*, *Error* and *Empty* values |
| **Column distribution** | *Distinct* values (different ones) and *unique* values (seen once) |
| **Column profile** | Detailed statistics of the selected column: min, max, empty count... |

**Important:** profiling looks at the **first 1,000 rows** by default. Click *Column profiling based on top 1000 rows* at the bottom left and choose **based on entire data set** to get the right numbers.

> **[Screenshot to add]** The `status` column of `orders_raw.csv` with Column quality and Column distribution on, and the *entire data set* menu.

Power Query compares text **character by character**: `Completed`, `completed` and ` Completed ` are three different values. Profiling reveals this before it breaks a report.

## Lesson 6. Clean the data

The most used actions (**Home** and **Transform** tabs):

| Action | Where | Use it to |
|---|---|---|
| **Choose / Remove Columns** | Home | Drop unused columns |
| **Rename** | Double-click the header | Give clear names |
| **Filter rows** | Arrow in the header | Keep / drop rows by a condition |
| **Replace Values** | Transform | Replace one value with another (`null` included) |
| **Trim** | Transform → Format | Remove spaces at the **start and end** of text |
| **Clean** | Transform → Format | Remove non-printable characters (line breaks, tabs) |
| **Capitalize Each Word** | Transform → Format | Upper-case each word's first letter: `NGUYEN minh anh` → `Nguyen Minh Anh` |
| **Remove Duplicates** | Home → Remove Rows | Remove duplicate rows |

Three classic mistakes:

1. **Remove Duplicates looks at the selected columns.** Select every column (Ctrl+A on the headers) to remove fully identical rows. With only `customer_id` selected, Power Query keeps one order per customer.
2. **Replace Values and *Match entire cell contents*.** When replacing `HCM` with `Ho Chi Minh City`, tick *Match entire cell contents* (under *Advanced options*), otherwise the `HCM` inside `TP HCM` is replaced too.
3. **Clean first, filter after.** Filtering `status = Cancelled` before Trim and Capitalize keeps only one of the spellings.

Step order matters: Power Query runs Applied Steps top-down. You can drag a step up or down, but check the result afterwards.

## Lesson 7. Add columns

**Split Column** (Home → Split Column → By Delimiter) splits a text column into several:

| Option | `Nguyen Minh Anh` split on space |
|---|---|
| Left-most delimiter | `Nguyen` · `Minh Anh` |
| Right-most delimiter | `Nguyen Minh` · `Anh` |
| Each occurrence of the delimiter | `Nguyen` · `Minh` · `Anh` |

**Custom Column** (Add Column → Custom Column): an M formula using other columns, written in square brackets:

```m
= [list_price] - [unit_cost]
```

Then set the new column's type (custom columns start as *Any*).

**Conditional Column** (Add Column → Conditional Column): a column from conditions, like nested IFs built with a dialog. Conditions are read **top-down** and the first true one wins, so put the strictest condition first.

> **[Screenshot to add]** The Conditional Column dialog with the `Budget` / `Mid-range` / `Premium` branches.

## Lesson 8. Merge & Append

Two ways to combine tables:

| | **Merge Queries** | **Append Queries** |
|---|---|---|
| Same as | SQL JOIN / XLOOKUP | UNION ALL / pasting below |
| Result | Adds **columns** from another table on a key | Adds the other table's **rows** below |
| UrbanCart example | Orders + category from `products.csv` | `orders_raw.csv` + `orders_2025_q4.csv` |

**Merge** (Home → Merge Queries): pick the second table, click the key column in both, choose the *Join Kind*:

- **Left Outer** (default): keeps every row of the first table. The most used.
- **Inner**: only rows that match in both tables.
- **Left Anti**: rows of the first table with **no** match in the second (find orphans).

After a merge, the new column holds a whole table: click the expand icon (two arrows) to pick the columns you need, and untick *Use original column name as prefix* for short names.

**Append** (Home → Append Queries → *as New*) stacks rows by **column name**. Both tables should use the same names; a column only one table has is `null` in the other table's rows.

> **[Screenshot to add]** The Merge Queries dialog between the Q4 orders and products, Left Outer selected, with the match count at the bottom.

## Power Query on the website

The course's query builder uses the step names of the Power Query Editor:

1. The **Source** step picks the starting table (like Get data + Navigator).
2. **Add a step…** to pick an action: Choose Columns, Trim, Replace Values, Filter Rows, Split Column, Custom Column, Conditional Column, Merge Queries, Append Queries, Group By...
3. Each step has the fields of the Power BI dialog (column, condition, value, *Match entire cell contents*...). Use the arrows to reorder steps, the bin to delete one.
4. **Run** shows the table after the last step on Test 1's data. The source tables are in the **Data** tab.
5. **Submit** once the table has the columns the statement asks for.

A Custom Column formula uses column names in square brackets: `[list_price] - [unit_cost]`, `[first_name] & " " & [last_name]`.
