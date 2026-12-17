# DAX Basics

**DAX** (Data Analysis Expressions) is Power BI's formula language. It looks like Excel (`SUM`, `IF`, `DIVIDE`), but DAX works on **columns and tables**, not cells. This topic goes from your first measure to `CALCULATE`, `ALL` and time intelligence: enough for every KPI of a sales dashboard. The problems use the UrbanCart star schema with `dim_date` (columns `date`, `year`, `quarter`, `month`, `month_name`), shown in the Data tab.

## Lesson 13. Calculated columns and measures

| | **Calculated column** | **Measure** |
|---|---|---|
| Computed | Once **per row**, at refresh | Whenever a visual needs it, **per cell** of the visual |
| Stored | In the table, uses memory | Not stored: just a formula |
| Context | **Row context**: sees the current row's values | **Filter context**: sees the cell's filters (year, region, slicers...) |
| Use it for | Attributes to filter / group by (order size, age band) | Aggregated numbers (revenue, rates, growth) |

A calculated column (**Table tools → New column**):

```dax
gross_amount = fact_orders[quantity] * fact_orders[unit_price]
```

A measure (**Home → New measure**):

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )
```

Rule of thumb: **need to filter / group by it → column; need a number → measure.** Most formulas of a report are measures.

Write columns with their table `fact_orders[quantity]`; write measures with brackets only `[Total Revenue]`. Keep every measure in an empty `_Measures` table (Home → Enter data).

> **[Screenshot to add]** The formula bar while creating `Total Revenue`, and the Data pane with the measure icon.

## Lesson 14. Aggregation functions

| Function | Meaning | UrbanCart example |
|---|---|---|
| `SUM ( column )` | Total | `Total Revenue = SUM ( fact_orders[sales_amount] )` |
| `COUNTROWS ( table )` | Number of rows | `Total Orders = COUNTROWS ( fact_orders )` |
| `DISTINCTCOUNT ( column )` | Number of different values | `Customers = DISTINCTCOUNT ( fact_orders[customer_id] )` |
| `AVERAGE ( column )` | Average | `Avg Quantity = AVERAGE ( fact_orders[quantity] )` |
| `MIN` / `MAX` | Smallest / largest | `Last Order Date = MAX ( fact_orders[order_date] )` |

A measure gives a different result in each cell because each cell has its own filter context: in the `2025` row of a table visual, `[Total Revenue]` only sums 2025 orders.

**In Power BI Desktop**, cards round by default (12.35bn, 5.85K); to read the whole number, select the card → Format → Callout value → **Display units = None**.

## Lesson 15. DIVIDE, IF and SWITCH

Always use `DIVIDE` instead of `/`: when the denominator is 0 (a month without orders) it returns BLANK instead of an error.

```dax
AOV = DIVIDE ( [Total Revenue], [Total Orders] )
Total Cost = SUM ( fact_orders[cost_amount] )
Margin % = DIVIDE ( [Total Revenue] - [Total Cost], [Total Revenue] )
```

Note: a **ratio of sums**, not an average of ratios. `Margin %` divides total profit by total revenue, so big orders weigh more than small ones.

`IF` gives two branches; `SWITCH ( TRUE (), ... )` gives many and reads better than nested `IF`s:

```dax
order_size =
SWITCH (
    TRUE (),
    fact_orders[sales_amount] >= 5000000, "Large",
    fact_orders[sales_amount] >= 1000000, "Medium",
    "Small"
)
```

`SWITCH ( TRUE (), ... )` returns the result of the **first true condition**, so test the highest threshold first. `order_size` is a calculated column (we group by it), not a measure.

Percent format: select the measure → **Measure tools → Format → Percentage**, 2 decimals.

## Lesson 16. CALCULATE basics

`CALCULATE` is the most important DAX function: it **evaluates an expression in a modified filter context**.

```dax
Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )
```

Read it as: "compute `[Total Revenue]`, adding the filter `status = Completed`". This filter stacks with the cell's existing filters (year, region, slicers). From here on **`[Revenue]` (Completed orders) is the course's main revenue KPI**: cancelled and returned orders bring no money.

You can add several filters, including on dimension columns:

```dax
App Revenue =
CALCULATE ( [Revenue], dim_channel[channel_name] = "App" )

Cancelled Orders =
CALCULATE ( [Total Orders], fact_orders[status] = "Cancelled" )

Cancellation Rate = DIVIDE ( [Cancelled Orders], [Total Orders] )
```

In `Cancellation Rate` the denominator `[Total Orders]` has no status filter, so it counts **every** order: the right definition of a cancellation rate.

> **[Screenshot to add]** A table visual by `dim_channel[channel_name]` with `Total Revenue`, `Revenue` and `Cancellation Rate`.

## Lesson 17. Percent of total with ALL

`ALL` **removes filters** from a table or a column. Inside `CALCULATE` it gives the "grand total" denominator:

```dax
Revenue % of Total =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )
```

In the Electronics row the numerator is filtered on Electronics; the denominator removed every product filter, so it is the revenue of all categories. Other filters (the slicer's year, the status inside `[Revenue]`) **stay**.

`ALL` on a **column** removes that column's filter only:

```dax
Region % =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[region] ) ) )
```

With a 2025 filter the denominator is still the 2025 revenue. `ALL ( fact_orders )` would also remove the year filter (it reaches `fact_orders` through the relationship) and divide by both years.

**Quick check:** the rows of a share measure add up to 100%. If every row shows 100%, the `ALL` is missing.

## Lesson 18. First steps in time intelligence

Time intelligence needs a date table **marked as date table** and related to the fact table (lesson 11). Always pass `dim_date[Date]`, never `fact_orders[order_date]`.

```dax
Revenue YTD = TOTALYTD ( [Revenue], dim_date[Date] )

Revenue LY =
CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[Date] ) )

Revenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )
```

| Measure | In the June 2025 row |
|---|---|
| `[Revenue]` | Revenue of June 2025 |
| `[Revenue YTD]` | January 1st → June 30th 2025 |
| `[Revenue LY]` | Revenue of June 2024 |
| `[Revenue YoY %]` | (June 2025 − June 2024) / June 2024 |

At year level `SAMEPERIODLASTYEAR` shifts the whole of 2025 to 2024, so `[Revenue YoY %]` in the 2025 row is the full-year growth. The 2024 rows are blank: the date table starts in 2024.

> **[Screenshot to add]** A matrix by Year → Month with the four measures above.

## DAX on the website

1. Read **The graded visual** in the statement: rows, slicers and the measures to define (Values).
2. Write each definition as a block starting at the beginning of a line: `Measure name = formula`, or `table[column] = formula` for a calculated column. Long formulas can span lines; indent the following lines.
3. Use the **exact names** of the measures under Values; helper measures are fine (e.g. `Total Revenue` reused by `Revenue`).
4. **Run** shows your visual on Test 1. **Submit** also grades it on the hidden dataset.
5. Measures return raw numbers: a ratio is a fraction (`0.28` for 28%), no formatting needed.

Comments start with `--` or `//`. Table and column names ignore case (`dim_date[Date]` = `dim_date[date]`).
