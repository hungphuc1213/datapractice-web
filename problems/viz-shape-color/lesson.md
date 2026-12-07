# Visual Encoding: Shape & Colour

**Visual encoding** is the process of translating data into visual form. Every chart maps data to *visual variables* — position, length, shape, colour, size, line style — and chooses them so that the important difference is the easiest one to see.

## 1. Visual variables

Unique graphical attributes can encode both **quantitative** data (price, temperature, speed) and **qualitative** data (category, flavour, status). Bertin's visual variables (position, size, shape, value, colour, orientation, texture, and later extensions) are the toolbox. A useful rule: the eye compares **position and length** most precisely, then angle and area, and colour intensity least precisely. Put the most important comparison on position or length.

## 2. Shape and level of detail

Shapes can be playful and curvy or precise and high-fidelity. Match the **level of shape detail** to the purpose:

- Data meant for **close exploration** (a dashboard people click and hover on) needs precise shapes large enough to interact with: real touch-target sizes, visible points, tooltips.
- Data meant to express a **general idea or trend** (a slide for a meeting) can use simpler shapes with less detail: a smooth line, a few bars, no markers on every point.

## 3. The four uses of colour

| Use | What colour does | Example |
|---|---|---|
| **Distinguishing categories** | Different hues for different groups | One colour per channel: App, Web, Store |
| **Representing quantity** | Light-to-dark scale for low-to-high values | A heatmap of orders by hour and day |
| **Highlighting specific data** | One strong colour, everything else grey | The month that missed KPI in red, other months grey |
| **Expressing meaning** | Colours with an agreed meaning | Green = above target, red = below target |

![Four uses of colour](/lessons/viz-shape-color/colour-uses.svg)

## 4. Rules for colour

- **Use highlights sparingly.** Colour draws the eye only if most of the chart is neutral. A substantial amount of highlight colour distracts and hinders focus.
- **Keep a consistent colour code.** The same category keeps the same colour on every chart of a deck; set the palette once (in your BI tool, set the data styles before building).
- **Not too many colours.** More than 5–6 categorical colours become hard to tell apart; group small categories into "Other" or use labels.
- **Use the right palette type.** Categorical for groups, sequential (one hue, light→dark) for amounts, diverging (two hues around a midpoint) for above/below a target or zero.
- **Respect meanings.** Do not use red for a good result; avoid relying on red vs green alone for colour-blind readers — add labels or icons.
- **Contrast.** Series must be distinguishable; text on coloured backgrounds must stay readable.

## 5. A quick makeover

Before: ten coloured bars, a rainbow legend, a 3D effect. After: bars sorted, all grey except the one the tagline talks about, a direct label on it, no legend. Same data, a message visible in two seconds.

![A chart makeover](/lessons/viz-shape-color/makeover.svg)

## Key takeaways

- Encode the most important comparison with position or length.
- Shape detail follows purpose: precise for exploration, simple for a general trend.
- Colour has four jobs: categories, quantity, highlight, meaning — and works best when used sparingly and consistently.
