# Visualization

Correct measures are only half the job: readers must **see the answer within seconds**. This topic covers choosing the right visual for each question, slicers and interactions between visuals, formatting for readability, and laying out a clean one-page dashboard.

## Lesson 19. Choose the right visual

Start from the **question**, not from the chart:

| Question | Visual | UrbanCart example |
|---|---|---|
| What is the headline number? | **Card** (or KPI) | Revenue 2025 |
| How does it change over time? | **Line chart** | Monthly revenue, with Revenue LY |
| Which group is the biggest / smallest? | **Bar chart** (horizontal), sorted descending | Revenue by category, by city |
| What share of the total is each part? | **100% bar** or **donut** (4-5 parts at most) | Channel shares |
| Detailed numbers across dimensions? | **Table / Matrix** | Revenue by year × month |

A few rules:

- Horizontal bars read long labels (cities, products) better than columns.
- The value axis of a bar / column chart starts at 0.
- Use a donut only with few parts; with many, use a bar chart.
- Lines are for continuous time; never join categories with a line.

> **[Screenshot to add]** The same revenue by category as a pie chart and as a bar chart sorted descending, side by side.

## Lesson 20. Slicers and interactions

A **slicer** is a filter readers click themselves. Add the **Slicer** visual and drop a dimension column on it (`dim_date[Year]`, `dim_product[category]`, `dim_customer[city]`).

Several slicers combine with **AND**: 2025 + Fashion + Da Nang means every visual only counts orders matching all three.

The **Filters** pane has three levels:

| Level | Applies to |
|---|---|
| Filters on this visual | The selected visual |
| Filters on this page | Every visual of the page |
| Filters on all pages | The whole report |

**Interactions between visuals:** clicking a column of a chart filters (or highlights) the other visuals. To change it: select the source visual → **Format → Edit interactions**, then pick *Filter*, *Highlight* or *None* on each other visual. If a card "does not react" to a slicer, its interaction is almost certainly *None*.

> **[Screenshot to add]** Edit interactions mode with the Filter / Highlight / None icons on the visuals.

## Lesson 21. Formatting

Good formatting makes numbers readable; it is not decoration:

- **Data labels:** on for bar charts so readers do not trace the axis. On line charts, only at the last or key points.
- **Units:** Display units (Millions, Billions) on overview visuals; full numbers in detailed tables.
- **Conditional formatting:** in a table / matrix, select a column → **Cell elements** → *Background color* or *Data bars*, or *Font color* by rules (e.g. negative YoY % in red, positive in green).
- **Visual titles** state the answer, e.g. "Electronics is over a third of 2025 revenue" instead of "Revenue by category".
- **Remove clutter:** no unneeded gridlines, borders and backgrounds; 2-3 colours, one accent for what matters.

## Lesson 22. Lay out a one-page dashboard

The standard overview layout (read in a Z, left to right, top to bottom):

```
┌──────────────────────────────────────────────────────┐
│ Page title                       Slicers: Year, Channel│
├──────────┬──────────┬──────────┬─────────────────────┤
│ Revenue  │ Orders   │ AOV      │ Margin %            │  ← KPI cards
├──────────┴──────────┴──────────┴─────────────────────┤
│ Line chart: monthly revenue vs last year              │  ← trend
├──────────────────────────┬───────────────────────────┤
│ Bar: revenue by category │ Bar: revenue by city      │  ← breakdowns
└──────────────────────────┴───────────────────────────┘
```

- The most important information goes **top left**.
- **Align to a grid:** View → *Gridlines* and *Snap to grid*; visuals of a row share the same height.
- About **6-8 visuals** per page at most. More means another page.
- Use one **theme** (View → Themes) instead of colouring visuals one by one.

Topic 6 builds exactly this page for UrbanCart in 2025.

> **[Screenshot to add]** A finished dashboard with the layout above (can be taken after the topic 6 case study).
