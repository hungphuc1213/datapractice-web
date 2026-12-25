# BI workflow & semantic model

UrbanCart's December revenue meeting got stuck on a single number. For the same two years, 2024-2025, Sales reported 3.24 billion VND and Finance reported 2.93 billion. Neither side miscalculated. Sales added every order, Finance only added completed ones, and the 306 million gap comes from two departments reading the word "revenue" differently.

![Same data, two definitions: all orders and completed orders](/pbi/visual-119.webp)

This course follows a complete BI project that solves exactly this problem. In the first lesson you meet the layers of a BI solution, see what a semantic model is for, and learn to agree on metric definitions before drawing any chart.

## The four layers of a BI solution

| Layer | Question it answers | In Power BI | Deliverable |
|---|---|---|---|
| Ingestion & preparation | Where does the data come from, can we trust it? | Power Query | Standardised queries |
| Semantic model | How do entities relate, how are metrics defined? | Model view, DAX | Star schema and measures |
| Presentation | Which decision does the reader make? | Report view | Report pages |
| Distribution | Who sees it, how fresh is it? | Power BI Service | App, permissions, refresh schedule |

When a number is wrong, trace it back through these layers. Fix the layer where the error starts and every report after it becomes correct. Fix it on a chart and only that chart is right.

For example, a report shows two bars for the same city, one called "Ha Noi" and one called "ha noi". The chart only draws what it receives and the measure adds up correctly, so neither of those layers is to blame. When you reach data preparation, you find that the city column was never standardised. One extra step in Power Query fixes every report. If you simply hide one bar, the chart looks tidier but revenue is missing.

## What is a semantic model?

The **semantic model** is the middle layer that holds the tables, relationships and measures. A report does not store data; it only sends queries to the model.

![UrbanCart's semantic model: fact_orders in the middle, four dimensions around it](/pbi/model.webp)

The benefit grows with the number of reports. One `Revenue` measure serves many pages and many reports. When Finance changes the definition, you edit one formula instead of hunting through charts. Colleagues who build their own reports get the same number as you.

## Getting to know Power BI Desktop

![Power BI Desktop with five numbered areas](/pbi/report-numbered.webp)

| No. | Area | Use it to |
|---|---|---|
| 1 | View switcher | Move between Report, Table, Model and DAX query view |
| 2 | Pane buttons | Open the Data, Build and Format panes |
| 3 | Build pane | Choose the visual type, assign fields to axes and values |
| 4 | Filters pane | Filter a visual, a page or the whole report |
| 5 | Insert group | Add visuals and text boxes |

Four commands on the Home tab appear in every project. **Get data** adds a new source. **Transform data** opens Power Query Editor, where you standardise the data. **Refresh** reads the sources again, reruns every Power Query step and updates the model. **Publish** sends the semantic model and the report to the Power BI Service.

![The Get data menu with common connectors](/pbi/get-data.webp)

In Get data, pick the connector that matches the format of the source. A `.csv` file uses *Text/CSV*, an `.xlsx` file uses *Excel workbook*, and data in a database uses that database's own connector, such as *SQL Server*.

## Choosing a storage mode

The **storage mode** decides whether data is loaded into the model or stays at the source. With CSV and Excel files, Power BI always loads the data. With a database such as SQL Server, you choose when you connect. Three modes are common:

| Mode | How it works | Good for | Trade-off |
|---|---|---|---|
| Import | Data is compressed in memory (VertiPaq engine) | Most management reports | As fresh as the last refresh |
| DirectQuery | Each interaction queries the source | Very large or near real-time data | Speed depends on the source, some features are limited |
| Composite | A mix of both | Large facts with small dimensions | A more complex model |

UrbanCart has a few thousand orders a year and reads its reports in the morning, so Import makes sense. Start with Import in most projects and change it only when you have a clear reason.

## Agree on metric definitions before charts

Before you open Power BI, sit down with the people involved and agree on definitions. For UrbanCart, the core consists of four metrics:

| Metric | Definition | Scope |
|---|---|---|
| Total Revenue | Sum of `sales_amount` | Every order status |
| Revenue | Sum of `sales_amount` | Completed orders only |
| AOV | Revenue / number of orders | Same set of orders on both sides |
| Cancellation Rate | Cancelled orders / all orders | By order date |

The "Scope" column looks simple but prevents a lot of arguments. Suppose 100 orders include 80 completed, 12 cancelled and 8 returned. Cancelled over completed gives 12 / 80 = 15%. Cancelled over all orders gives 12 / 100 = 12%. Both are called "cancellation rate", so you have to state which one you use.

## How exercises work in this course

Two quizzes follow each lesson. Every question comes with a Power BI screenshot: study it, choose A, B, C or D, and read the explanation as soon as you submit.

Practice comes in two forms. In Power Query exercises you pick each transformation step from a list and fill in its settings; the names match *Applied steps*. In DAX exercises you write measures in an editor and the system calculates the visual described in the task. Press **Run** to compare your result with the picture in the task, then press **Submit** once they match. You do not need Power BI Desktop.

Grading is based on results, so you are free to write your own way. Your answer also runs on a second dataset that you cannot see, which means a hard-coded number will not pass.

> [!TRY]
>
> Which layer would you fix in each case?
>
> 1. Revenue includes cancelled orders although Finance excludes them.
> 2. At noon the report still shows yesterday's data.
> 3. The CEO cannot find the main KPI.
> 4. 30 orders appear twice.

> [!ANSWER]
>
> 1. The semantic model, because the definition in the measure has to change.
> 2. Distribution, specifically the refresh schedule.
> 3. Presentation, meaning the page layout.
> 4. Preparation, by removing duplicates in Power Query.

## In short

Numbers usually disagree because definitions do, so settle those first. When something is wrong, trace it back through the layers and fix it where it starts. Shared logic lives in the semantic model, while the report only presents it.
