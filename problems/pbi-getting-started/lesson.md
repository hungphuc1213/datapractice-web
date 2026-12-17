# Getting Started with Power BI

Power BI is the most widely used BI (Business Intelligence) tool in companies today. With it, a Data Analyst covers the whole workflow: get data from many sources, clean it, link the tables into a model, write formulas for the KPIs and present them as a dashboard other people filter and explore themselves. This topic installs the tool, tours the interface and sets out the 5-step workflow the whole course follows.

In this course you work with **UrbanCart**, a fictional e-commerce company selling electronics, home goods, fashion, beauty and sports products in 2024-2025. Every number is invented for the course.

## Lesson 0. Power BI in your browser

This course **needs no Power BI Desktop install**: every exercise runs on the web, on Windows, a MacBook or a tablet.

| Part | In Power BI Desktop | On the course website |
|---|---|---|
| Power Query (topic 2) | Home / Transform / Add Column ribbons, Applied Steps | **Query builder**: add steps (Source, Trim, Replace Values, Merge...) with the same names as Power BI |
| DAX (topics 3-6) | New measure / New column formula bar | **DAX editor**: write `Measure name = formula`, the grader builds the visual |
| Data | Excel / CSV files | The **Data** tab of each problem: a preview of the UrbanCart tables |

Each problem has two buttons:

- **Run**: runs your work on Test 1's data and shows the result (the table after your Power Query steps, or the visual computed from your DAX measures).
- **Submit**: grades it on Test 1 and on a **hidden** UrbanCart dataset (other numbers, same structure). The formula must be right: a typed-in number never passes.

What you learn here works as-is when you open Power BI Desktop at work: same Power Query step names, same DAX syntax.

> **[Screenshot to add]** A DAX problem on the website: the statement on the left, the DAX editor and the Run result on the right.

## Lesson 1. What is Power BI

**BI (Business Intelligence)** turns raw data into information people decide with. Excel can build reports too, but Power BI differs in four ways:

| | Excel | Power BI |
|---|---|---|
| Volume | About 1 million rows per sheet, slower as files grow | Tens of millions of rows thanks to its compressed engine (VertiPaq) |
| Several tables | VLOOKUP / XLOOKUP each column across | Tables linked by **relationships**, no copied columns |
| Updates | Paste new data, fix the formulas | Click **Refresh**: Power Query replays every cleaning step |
| Sharing | Files sent back and forth | Publish once; viewers filter it on the web or their phone |

The Power BI family has three parts:

- **Power BI Desktop**: the free Windows app where reports are built (cleaning, model, DAX, visuals). The course exercises reproduce it on the web.
- **Power BI Service** (app.powerbi.com): publishing, sharing and scheduled refresh. It needs a **work or school email**: Gmail or Outlook.com addresses cannot sign up.
- **Power BI Mobile**: the phone app to read reports.

Analysts use Power BI for KPI dashboards (revenue, orders, conversion), recurring reports that refresh themselves, and quick answers to ad-hoc questions by filtering and drilling down.

## Lesson 2. The interface

The left bar holds three views:

| View | Used to |
|---|---|
| **Report view** | Drag visuals, design report pages |
| **Table view** (formerly Data view) | See each table's data and row count, create calculated columns |
| **Model view** | See the tables and their relationships |

On the right of the Report view there are three panes:

- **Data** (formerly Fields): tables, columns and measures. Σ marks a numeric column, the calculator icon a measure.
- **Visualizations**: pick a chart type, drop columns into its wells (X-axis, Y-axis, Legend, Values...) and format it (paint-brush icon).
- **Filters**: filters on one visual, one page or the whole report.

The **Power Query Editor** is a separate window (Home → **Transform data**) where data is cleaned before it is loaded into the model.

> **[Screenshot to add]** The Report view numbered 1-5: the three views, the Data pane, the Visualizations pane, the Filters pane, the ribbon.

## Lesson 3. The 5-step workflow

Every Power BI report goes through 5 steps, and so does the course:

1. **Get data**: connect the sources (Excel, CSV, databases...). → Topic 2.
2. **Transform**: clean and shape the data in Power Query. → Topic 2.
3. **Model**: link tables with relationships, add a date table. → Topic 3.
4. **Calculate & Visualize**: write DAX measures, build visuals. → Topics 4 and 5.
5. **Share**: save, export and share the report. → Topic 6.

### Example: the 5 steps on UrbanCart

1. **Get data**: the `orders_raw` table exported from the sales system.
2. **Transform**: remove duplicate orders, standardize `status` (`completed`, ` Completed ` → `Completed`).
3. **Model**: link `fact_orders` with `dim_customer`, `dim_product`, `dim_channel`, `dim_date`.
4. **Calculate & Visualize**: a `Revenue` measure = sales of Completed orders, by month and by category.
5. **Share**: the Sales Overview page goes to the CEO, who filters it with slicers.

When you click the 2025 column of a chart, the other visuals of the page filter themselves to that year. This **cross-filtering** is what makes a dashboard interactive.

## How the exercises work

- **Power Query problems** (topic 2): build a query with steps; the result is a table, compared with the expected table (row order does not matter).
- **DAX problems** (topics 3-6): write measures / calculated columns. The statement describes a visual (rows, slicers, values); the grader builds it with your measures and compares it with the answer.

When it is not right yet, the result says where: missing columns, more or fewer rows, or which column has wrong values, with a hint about the usual mistake.
