# Chart Selection

Choosing the chart is choosing the question. Start from what you want the reader to see — a comparison, a trend, a share — and the chart type follows.

## 1. The 8 chart families

| Family | Question it answers | Data | Typical charts |
|---|---|---|---|
| **Comparison** | How do categories differ, which ranks first? | Discrete or continuous | Bar, column, grouped bar |
| **Data over time** | How does it change, what is the trend? | Continuous | Line, area, timeline, Gantt |
| **Proportions** | How big is each part, how do magnitudes compare? | Discrete, categorical | Pie, donut, stacked bar, treemap |
| **Parts-to-a-whole** | How do the parts add up to the total? | Discrete, categorical | Stacked bar/column, 100% stacked, waterfall |
| **Correlations** | Does one variable move with another? | Any | Scatter, bubble, heatmap |
| **Distribution** | How are values spread, what shape? | Continuous | Histogram, box plot, density |
| **Flow** | How do entities move through a process? | Text / categories | Sankey, funnel, flowchart |
| **Connections** | How are things linked in a network? | Any | Network diagram, chord |

![The eight chart families](/lessons/viz-chart-selection/chart-families.svg)

## 2. Four classic choices

**Bar vs column.** Both compare categories. Use **horizontal bars** when category names are long or there are many categories (labels stay readable, easy to rank top to bottom). Use **columns** for few categories with short labels, or when the categories are time periods.

**Line vs area.** Both show change over time. A **line** is best for exact trends and for comparing several series. An **area** emphasises volume or a cumulative total; stacked areas show how parts contribute over time, but more than 3–4 stacked series become hard to read.

**Pie vs stacked bar.** A **pie** works for a single whole with 2–5 parts where one share stands out. To compare shares **across several groups** or periods, or when there are many parts, use a (100%) **stacked bar**: lengths are easier to compare than angles.

**Bubble vs scatter.** A **scatter plot** shows the relationship between two numeric variables. A **bubble chart** adds a third variable as bubble size; use it only when that third variable matters, since sizes are hard to compare precisely.

## 3. A short decision path

1. Is time on the x-axis? → line (trend) or column (few periods).
2. Comparing categories? → bar/column, sorted.
3. Shares of a total? → one total: pie (≤5 parts) or bar; several totals: 100% stacked bar.
4. Relationship between two measures? → scatter (bubble for a third).
5. Spread of values? → histogram or box plot.
6. Steps of a process or movement between states? → funnel or Sankey.

![A short decision path for choosing a chart](/lessons/viz-chart-selection/decision-path.svg)

## 4. One chart, one message

If a chart tries to show a trend, a ranking and a share at once, split it. A slide can hold at most two charts, and each should prove one point of the tagline.

## Key takeaways

- Pick the family from the question: comparison, time, proportion, parts-to-whole, correlation, distribution, flow, connection.
- Horizontal bars for long labels and rankings; lines for trends; stacked bars to compare shares across groups.
- Bubbles only when the third variable matters.
