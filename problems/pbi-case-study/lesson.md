# Share & Case Study

The last topic puts everything together: save and share a report, then build UrbanCart's **Sales Overview 2025** page yourself, from the measures to the layout, as the "CEO" asks.

## Lesson 23. Save and share

| Way | How | The receiver needs |
|---|---|---|
| **.pbix file** | File → Save | Power BI Desktop to open it |
| **PDF** | File → **Export → Export to PDF** | A PDF reader (no filtering) |
| **PowerPoint** | Needs Power BI Service (Export → PowerPoint) | A Power BI account |
| **Publish** | Home → **Publish** to a Power BI Service workspace | A Power BI account in the same organization (or a shared link) |

Good to know:

- A `.pbix` file holds the loaded data: never send a file with sensitive data to people who must not see it.
- The paths of the source files (CSV, Excel) are stored as they are. Someone opening your `.pbix` must fix them: **Transform data → Data source settings → Change Source**.
- **Publishing is optional in this course:** Power BI Service needs a work or school email and refuses Gmail / Outlook.com addresses. If your company has Power BI, publish the case-study report to **My workspace** and open it on your phone with the Power BI Mobile app.

> **[Screenshot to add]** The File → Export menu with Export to PDF.

## Lesson 24. Case study: Sales Overview 2025

**The CEO's brief:** "I need one page for the year-end review: how much we sold in 2025, the monthly trend versus last year, which categories and cities lead, and which channels customers buy through. Completed orders only."

### Step 1. The measures

Reuse the topic 4 measures and add these for completed orders:

```dax
Completed Orders = CALCULATE ( [Total Orders], fact_orders[status] = "Completed" )
Completed Cost = CALCULATE ( [Total Cost], fact_orders[status] = "Completed" )
AOV (Completed) = DIVIDE ( [Revenue], [Completed Orders] )
Margin % (Completed) = DIVIDE ( [Revenue] - [Completed Cost], [Revenue] )
Channel % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_channel ) ) )
```

Rule: numerator and denominator count **the same orders**. Completed revenue divided by every order understates the AOV.

### Step 2. Build the page with the topic 5 layout

1. **Page filter:** `dim_date[Year]` = 2025 (Filters on this page).
2. **KPI row:** four cards `Revenue`, `Completed Orders`, `AOV (Completed)`, `Margin % (Completed)`. → Case study 1.
3. **Trend:** a line chart with `dim_date[Month]` on the X-axis, `[Revenue]` and `[Revenue LY]` as values; add `[Revenue YoY %]` to the tooltips. → Case study 2.
4. **Breakdowns:** bar charts of `[Revenue]` by `dim_product[category]` and by `dim_customer[city]`, sorted descending; a donut or 100% bar of `[Channel %]` by `dim_channel[channel_name]`. → Case study 3.
5. **Finish:** page title, a Channel slicer, visual titles that state the conclusion, everything aligned.

> **[Screenshot to add]** The finished Sales Overview 2025 page.

### Step 3. Check before you submit

- [ ] Every visual is filtered on 2025 and counts Completed orders only.
- [ ] The months of the line chart run 1 → 12.
- [ ] The channel shares add up to 100%.
- [ ] Bar charts are sorted descending, and you read values instead of judging close bars by eye.
- [ ] Each visual has a title that states a conclusion.

### Read it like an analyst

The numbers are half the job. Before the meeting, write three sentences for the CEO: how much 2025 grew and which month contributed most; which category carries the largest share; which channel is growing. That is the step from "making a report" to "telling a story with data", the subject of the Data Storytelling course.
