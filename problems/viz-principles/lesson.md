# Why Good Charts Matter & The 3 Principles

Look at a chart for five seconds: can you say what it is about? If not, the chart has failed, however correct its numbers are. This course is about making charts and slides that answer that question instantly.

## 1. Why a good chart is important

Data, narrative and visuals work together. When the visual part is weak, three things happen:

- **Limited engagement**: the audience stops reading after the first glance.
- **Difficulty in making connections**: people cannot see the trend or comparison you saw.
- **Lack of credibility**: a confusing or distorted chart makes people doubt the analysis behind it.

## 2. What data visualization is

> **Data visualization = Information design + Knowledge compression**

Data visualization depicts information in graphical form to tell a story for decision making. It turns dense, complex information into visuals that make it easy to **compare** values and to **tell a story**, for a handful of data points or for a large multivariate dataset.

- *Information design*: choosing what to show and arranging it so the eye finds it.
- *Knowledge compression*: replacing a table of 200 numbers with one shape the reader understands in seconds.

## 3. The three principles

| Principle | Meaning | In practice |
|---|---|---|
| **Accurate** | Prioritise accuracy, clarity and integrity; never distort the data | Bars start at zero, axes are labelled, nothing is cut to exaggerate a change |
| **Helpful** | Help users navigate the data with context, emphasising exploration and comparison | A clear title with the message, highlights, benchmarks, annotations of events |
| **Scalable** | Adapt to different screen sizes and to users' needs for depth and complexity | The chart still reads on a phone; details can go to a tooltip, an appendix or a drill-down |

![Accurate, helpful, scalable](/lessons/viz-principles/three-principles.svg)

Accuracy comes first: a chart that is helpful but misleading is worse than no chart.

## 4. Common ways charts distort data

- A bar chart whose y-axis starts at 900 instead of 0 makes a 3% difference look like a doubling.
- Two y-axes with different scales suggest a relationship that is just a scaling choice.
- Cumulative totals shown without saying so: they always go up.
- 3D effects and perspective that make the front slice of a pie look bigger.
- Uneven time steps on the x-axis (missing months) that hide a drop.

![A truncated axis exaggerates the change](/lessons/viz-principles/truncated-axis.svg)

## 5. A quick test before sharing a chart

1. Can someone say the main message in one sentence after 5 seconds?
2. Would the message stay the same if the axis started at zero and all periods were shown?
3. Is there anything on the chart (gridlines, colours, labels) that does not help the message?
4. Will it still read on the smallest screen it will be viewed on?

## Key takeaways

- A chart should be understood in a few seconds; otherwise it costs attention and credibility.
- Data visualization compresses knowledge into a picture designed for a decision.
- Accurate, Helpful, Scalable — in that order of priority.
