# Interactive Reports

The sales report of UrbanCart has 14 pages. Page 3 shows revenue by month, page 4 orders by month, page 5 average order value by month, always with the same chart. Managers only open the first page, and every colour change has to be made 14 times.

Good interaction is not about adding buttons. It lets readers answer their next question without sending you a message. Most of this lesson is done with the mouse in Power BI Desktop, and a few places need a short measure.

## 1. One chart, several metrics

A **field parameter** lets the reader choose the metric with a slicer:

1. Go to **Modeling > New parameter > Fields**.
2. Drag the measures `Revenue`, `Orders` and `Average Order Value` into the list, give it a name and click **Create**. Power BI creates a small table and a slicer.
3. Drag the new field to the Y-axis of the chart.

Three pages are now one. A parameter can also hold **columns**, such as region, category and channel_name. Put it on the X-axis and readers choose for themselves how to split the numbers.

Before this feature existed, people used a separate table that is not connected to the model, plus a measure that reads the choice. You will still find this in many older reports, and it is useful when every choice needs its own logic:

```dax
Selected Metric =
SWITCH (
    SELECTEDVALUE ( metric_list[metric_name], "Revenue" ),
    "Revenue", [Revenue],
    "Orders", [Orders],
    "Average Order Value", [Average Order Value]
)
```

![How the choice in the slicer reaches the chart](/lessons/pbii-interactive-reports/selected-metric.svg)

The second argument of `SELECTEDVALUE` is the default. Without it, the chart is empty until the reader chooses something.

## 2. What-if: "What if we raise prices by 5%?"

Go to **Modeling > New parameter > Numeric range** and enter the minimum, the maximum and the step. Power BI creates a table of numbers, a measure that reads the chosen value, and a slider. What is left is a scenario measure:

```dax
Revenue Scenario =
[Revenue]
    * ( 1 + [Price Change Value] )
    * ( 1 - [Volume Loss Value] )
```

Revenue in 2025 was 1,527.8 million. With prices up 5% and 3% fewer units sold, the result is 1,527.8 × 1.05 × 0.97 = 1,556.1 million, a gain of 1.85%.

Let readers change both numbers. A scenario that raises prices and says nothing about volume always looks good, and it misleads. Write the assumption right next to the slider.

## 3. Share of the current selection

The reader picks three categories in the slicer. Should the share refer to these three or to the whole company?

| category | Revenue | Divided by `ALL` | Divided by `ALLSELECTED` |
|---|---|---|---|
| Beauty | 231,135,000 | 15.1% | 22.0% |
| Electronics | 566,700,500 | 37.1% | 54.1% |
| Fashion | 250,445,850 | 16.4% | 23.9% |
| Total | 1,048,281,350 | 68.6% | 100.0% |

`ALL` removes every filter on the column, the slicer included. `ALLSELECTED` only removes the filter of the row and keeps the slicer. Neither is always right. The mistake is to let readers guess, so say it in the column name: "% of company" or "% of selection".

## 4. Titles and colours that change by themselves

"Revenue by region" is a label, not information. A title should state the result and change when the reader filters:

```dax
Headline =
VAR Region = SELECTEDVALUE ( dim_customer[region], "All regions" )
RETURN
    Region & ": " & FORMAT ( [Achievement %], "0.0%" ) & " of target"
```

Select the chart, open **Format > General > Title**, click the **fx** button next to Text and pick this measure. Background and font colours have the same fx button. For those, write a measure that returns a colour code such as `"#2E9D63"`.

> [!WARNING] FORMAT turns a number into text
>
> The result of `FORMAT` is text. It cannot be added up, and it sorts alphabetically: "9.0%" comes after "10.0%". Use it for titles and sentences only. For columns in a table, set the format in **Measure tools**.

Do not rely on colour alone either. About one man in twelve has trouble telling red from green, so always show the number or an icon as well.

## 5. Going into detail: which tool?

| The reader wants to… | Use | How to turn it on |
|---|---|---|
| right-click a region and see its orders | **Drillthrough** | On the target page, drag `region` into the Drill through box |
| hover and see an extra small chart | **Tooltip page** | Page information > Allow use as tooltip |
| switch between chart and table, or clear all filters | **Bookmark** on a button | View > Bookmarks, View > Selection |

When you create a bookmark, look at the **Data** option. If it is on, the bookmark also stores the filters of that moment. A reader who has filtered North clicks "Show as table", and the filter is gone. For buttons that only show and hide things, turn Data off. For a "Clear filters" button it is the other way round: Data must be on.

## 6. Calculation groups: write it once for every measure

UrbanCart has 12 measures, and each needs a year-to-date, a last-year and a growth version. That makes 36 more measures that look almost the same. A **calculation group** puts the repeated part in one place:

```dax
YTD = CALCULATE ( SELECTEDMEASURE (), DATESYTD ( dim_date[date] ) )

LY = CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( dim_date[date] ) )
```

`SELECTEDMEASURE ()` means "whichever measure is in the visual". Create the group under **Model view > Calculation group**, then drag its column to the columns of a matrix. From then on the model no longer lets you drag a number column straight into a visual to have it summed, so make sure you have a measure for every number you need.

With five or six measures you do not need this. Think of a calculation group when you catch yourself copying and pasting formulas.

> [!TRY]
>
> The reader selects both North and South in the slicer. The title shows ": 97.1% of target", without a region. How do you change it so that it says "North, South: 97.1% of target"?
>
> ```dax
> Headline =
> SELECTEDVALUE ( dim_customer[region] ) & ": "
>     & FORMAT ( [Achievement %], "0.0%" ) & " of target"
> ```

> [!ANSWER]
>
> `SELECTEDVALUE` only returns a value when there is **exactly one** region. With two, it returns blank. `CONCATENATEX` joins the names of all selected regions:
>
> ```dax
> Headline =
> CONCATENATEX (
>     VALUES ( dim_customer[region] ),
>     dim_customer[region],
>     ", "
> ) & ": " & FORMAT ( [Achievement %], "0.0%" ) & " of target"
> ```
>
> If the list can get long, check the number of regions with `COUNTROWS` first and write "4 regions" instead of four names.

## In short

Start from the reader's next question and then choose the tool: a parameter to change the metric, drillthrough for details, a bookmark to change the presentation. Always have a default for when nothing is selected, and always say what a percentage is a percentage of.
