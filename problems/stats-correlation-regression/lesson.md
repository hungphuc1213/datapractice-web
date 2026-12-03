# Correlation & Linear Regression

"Does revenue go up when we spend more on ads?" is a question about the relationship between two numeric variables. Correlation measures how strongly they move together; regression turns the relationship into a formula you can forecast with.

## 1. Scatter plot first

Plot one variable against the other before computing anything. A scatter plot shows the direction, the shape (straight or curved), clusters and outliers, none of which a single coefficient reveals.

## 2. Pearson correlation

Pearson's r measures the strength of a **linear** relationship, from −1 to 1:

![Scatter plots with different correlations](/lessons/stats-correlation-regression/pearson-r.svg)

| r | Meaning |
|---|---|
| close to 1 | Strong positive linear relationship |
| close to 0 | No **linear** relationship (there may still be a curved one) |
| close to −1 | Strong negative linear relationship |

```python
df["ad_spend"].corr(df["revenue"])          # Pearson by default
```

r² (the square of r) is the share of the variation in one variable explained by a linear relationship with the other: r = 0.8 → r² = 0.64, so 64% of the revenue variation goes with ad spend.

## 3. Spearman rank correlation

Spearman's ρ is the Pearson correlation of the **ranks** (tied values get their average rank). It measures any **monotonic** relationship (always increasing or always decreasing, not necessarily straight) and is robust to outliers, because the largest value is simply rank n however large it is.

```python
df["staff"].rank().corr(df["revenue"].rank())   # Pearson on average ranks = Spearman
```

One airport store earning five times more than the others can drag Pearson's r far away from the pattern of all other stores, while Spearman stays close to it. When the two disagree a lot, look for outliers or a curved relationship.

## 4. Correlation is not causation

A strong correlation can come from:

- a **confounder** driving both variables (ice-cream sales and drownings both rise in hot weather);
- **reverse causation** (stores with high revenue get more staff, not the other way round);
- **coincidence** in small samples or when many pairs are tested.

To claim causation you need an experiment (A/B test) or a careful design that rules out the alternatives.

## 5. Simple linear regression

Regression fits the line y = intercept + slope × x that minimises the squared vertical distances (**least squares**):

![Regression line and residuals](/lessons/stats-correlation-regression/regression-residuals.svg)

slope = cov(x, y) / var(x)   intercept = ȳ − slope × x̄

```python
x, y = df["budget"], df["revenue"]
slope = x.cov(y) / x.var()
intercept = y.mean() - slope * x.mean()
forecast = intercept + slope * 250
```

- **Slope**: the expected change in y for one more unit of x. "Each extra million VND of budget goes with 3.2 million VND more revenue."
- **Intercept**: the predicted y when x = 0; often outside the data and not meaningful by itself.
- **r²**: in simple regression, the square of Pearson's r.
- Which variable is x matters: regressing budget on revenue gives a different line.

## 6. Using a regression responsibly

- Forecast only inside (or near) the range of x you observed; **extrapolation** assumes the line keeps going.
- Check the residuals (actual − predicted): a pattern means the relationship is not linear.
- A regression on observational data still shows association, not causation.

## Key takeaways

- Look at the scatter plot, then compute r; r measures linear association only.
- Use Spearman when there are outliers or a monotonic but curved relationship.
- slope = cov(x, y) / var(x); interpret it in business units and do not extrapolate far.
