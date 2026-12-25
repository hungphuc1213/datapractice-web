# Report design & interactions

The first draft sent to the CEO contained every figure, but the three most important numbers sat at the bottom of the page, under a five-colour pie chart. The CEO glanced at it and asked for exactly what was already there. The data was complete; the layout just did not help the reader find it.

![Draft page: KPIs pushed to the bottom](/pbi/kpi-bottom.webp)

This lesson shows you how to design a report page starting from the reader's decision, choose a suitable chart, arrange information in an easy order, and test slicers and interactions before you deliver.

## Start from the decision

Before you drag in the first visual, answer three questions. For UrbanCart the answers are:

- Who reads it? The CEO, for 5 minutes every Monday morning.
- What do they have to decide? Which channels and cities get the budget.
- What will they ask? Whether revenue is on track, and where the change comes from.

A visual that does not help with any of these belongs on a detail page.

## Choose the chart

| Relationship | Recommended visual | Example |
|---|---|---|
| Trend over time | Line chart | Revenue over 12 months |
| Comparison between groups | Sorted bar chart | Revenue by city |
| One headline metric | Card | Revenue, AOV |
| Share, few groups | 100% bar, or bar with % | Channel share |
| Exact lookup | Table, matrix | Monthly revenue and YoY |

![Same data: pie chart (A) and bar chart (B)](/pbi/pie-bar.webp)

People compare lengths much better than angles. In picture A it is hard to say which city leads. In picture B you see it at once, together with the exact value.

Even with a single table of revenue by city and month, the right chart depends on the question. To see which city leads, use a sorted bar chart. To see whether the company is growing, use a line chart with one line for the total. To look up Da Nang in March, a matrix is the most convenient.

## Arrange the page

Readers usually start at the top left. So put the KPIs at the top to show where things stand, the trend in the middle to show how it developed against last year, and the breakdown by city or category at the bottom to explain where the change comes from.

![Revised page: KPIs, trend, then breakdown](/pbi/dashboard.webp)

Aim for about 6 to 8 visuals per page, aligned to one grid with white space between the blocks.

## Help the reader see what matters

When there are few bars, show data labels and drop the gridlines. Use one main colour for the page and keep a contrasting colour for what needs attention. For numbers that should raise a flag, such as a negative YoY, conditional formatting changes the colour automatically. Add a label or symbol next to the colour, since not everyone distinguishes colours well.

![Large orders concentrate in Electronics](/pbi/size-slicer.webp)

Titles are the easiest thing to improve. Rather than describing what the chart contains, write what the reader should notice:

| Before | After |
|---|---|
| Revenue by month | November is the peak in both years, but 4.8% lower in 2025 |
| Orders by channel | App brings most orders |
| YoY % | Growth slows in the last two months |

One way to test yourself is to read only the titles and skip the charts. If the story of the page still makes sense, you have done well.

## Slicers and filters

![Two slicers combined: 2025 and Fashion](/pbi/slicers.webp)

When a reader uses several slicers, all conditions apply at the same time. The card showing 353 only counts Fashion orders in 2025. Besides slicers, the Filters pane has filters at three levels: visual, page and report. If a filter is invisible to the reader, for example test orders are excluded, add a note on the page.

## Interactions between visuals

When someone clicks a bar, the other visuals react in one of two ways. With **cross-filter** they keep only the related part. With **cross-highlight** the rest is dimmed.

![2025 selected: the 2024 column fades, the card is filtered](/pbi/cross-filter.webp)

Go to *Format* and choose *Edit interactions* to decide for each pair of visuals. A card with company-wide revenue, for example, should be set to *None*, so that the number does not change when the reader clicks a region.

![Edit interactions: Filter, Highlight, None](/pbi/edit-interactions.webp)

## From description to analysis

![Revenue by month, 2024 and 2025](/pbi/line.webp)

"November is the highest month" is only a description of this chart. An analyst notices that November is the peak in both years, so there is seasonality, and that the 2025 peak is about 4.8% below 2024. That is what makes it possible to discuss preparing for the next peak season. Each of your comments should contain the observation, a comparison and what it means for the decision.

> [!TRY]
>
> A report page for a sales director has 14 visuals, a pie chart with 11 cities, seven colours, and target achievement in the bottom right corner. Which four things would you change?

> [!ANSWER]
>
> 1. Move target achievement to the top left as a card.
> 2. Replace the pie with a sorted bar chart, for example the top 5 cities and an "Other" group.
> 3. Use one main colour, plus a contrasting one for whatever is below target.
> 4. Keep 6 to 8 visuals and move the detail to a second page.

## In short

Work out the reader's decision first and choose visuals afterwards. Put KPIs at the top, the trend in the middle and the breakdown below. Use sorted bars to compare and lines for time. Before delivering a report, test its slicers and interactions as carefully as its formulas.
