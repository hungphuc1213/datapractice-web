# Lines, Text, Axes, Legends & Annotations

Once the chart type and colours are right, the details decide whether the chart reads in two seconds or twenty: line styles, text, axes, legends and annotations.

## 1. Lines

Chart lines express qualities of the data: **hierarchy, highlights and comparisons**. Style them with dashes or varied opacity:

- **Solid** for actual values, **dashed** for targets, forecasts or benchmarks.
- **Full opacity** for the series you talk about, **faded** (lower opacity) for context series.
- A thicker line for the main series, thinner for the rest.

## 2. Typography: a clear hierarchy

Text labels several chart elements: (1) chart title, (2) data labels, (3) axis labels, (4) legend. The **chart title** has the highest level of hierarchy; **axis labels and the legend** the lowest. A reference scale (one typeface, regular weight):

![A clear text hierarchy on a chart](/lessons/viz-text-axes-annotation/text-hierarchy.svg)

| Element | Size |
|---|---|
| Chart title | 18pt (subtitle 14pt) |
| Data label (key number) | 22pt (sub-label 14pt) |
| Axis labels | 12pt |
| Legend labels | 12pt |

The highlighted number can be the largest text on the chart: it is the message. Headings and varying font weights signal importance, but use them sparingly with a limited number of styles.

## 3. Axes

A labelled axis shows the **scale and scope** of the data.

- **Bar charts start at zero.** Bar length encodes value; a baseline above zero makes differences look bigger than they are. (Line charts may zoom the y-axis to show variation, as long as the axis is labelled.)
- **Label only what helps.** Axis labels should reflect the most important insights, be used consistently across a report, and never get in the way of reading. Often you can drop the y-axis entirely and label the bars directly.
- **Keep text horizontal.** Rotated or vertical labels are hard to read; switch to horizontal bars if category names are long.
- **Remove gridlines** or make them very light; they rarely add information on a slide.

## 4. Legends

Legends describe what colours and shapes mean. Place the legend **close to the data**, in the same order as the series, or replace it with **direct labels** at the end of each line or on each bar — the reader no longer needs to look back and forth.

## 5. Annotations

Annotations point at **data points, outliers and noteworthy events**: "Campaign launch", "Tet holiday", "pipeline outage". They turn a chart into an explanation: the reader sees not only that revenue jumped but why. Keep each annotation short, close to the point, and in a muted colour unless it is the main message.

![Annotating an event](/lessons/viz-text-axes-annotation/annotation.svg)

## 6. A message title

Replace descriptive titles ("Revenue by month") with titles that state the insight: "Revenue rose 18% after the app relaunch". The title is the first thing read and should give away the conclusion.

## Key takeaways

- Solid vs dashed and opacity create hierarchy between actual, target and context lines.
- Title > data labels > axis labels and legend; one typeface, few styles.
- Bars start at zero, labels stay horizontal, gridlines go.
- Direct labels beat legends; annotations explain the why.
