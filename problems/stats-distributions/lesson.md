# Distributions

A mean and an SD summarise a column in two numbers. The **distribution** shows the whole picture: where values cluster, how far they spread and whether one side has a long tail. Look at it before choosing any statistic.

## 1. Histograms and bins

A histogram counts how many values fall into each interval (**bin**). The frequency table behind it is easy to build in pandas:

```python
labels = ["0-99", "100-199", "200-299", "300+"]
band = pd.cut(df["price"], bins=[0, 100, 200, 300, np.inf], right=False, labels=labels)
band.value_counts().reindex(labels, fill_value=0)
```

- `right=False` makes each bin include its lower edge: 100 goes to `100-199`. With the default `right=True`, 100 would land in the bin below.
- Keep empty bins (count 0): a gap in the distribution is information.
- Bin width changes the picture. Too wide hides the shape, too narrow shows noise. Try a few widths.

## 2. Shape: symmetric and skewed

| Shape | What you see | Typical business data |
|---|---|---|
| Symmetric, bell-shaped | One peak in the middle | Measurement errors, daily volume of a stable store |
| **Right-skewed** | Long tail to the right, mean > median | Income, order value, delivery time, session length |
| **Left-skewed** | Long tail to the left, mean < median | Scores on an easy test, age at retirement |
| Bimodal (two peaks) | Two groups mixed together | Weekday vs weekend orders, two customer segments |

![Symmetric, right-skewed and left-skewed distributions](/lessons/stats-distributions/shapes.svg)

A bimodal histogram usually means you should split the data before summarising it.

## 3. The normal distribution

The **normal** (Gaussian) distribution is the symmetric bell curve described by its mean μ and SD σ. Many things are roughly normal, and averages of large samples are normal even when the data is not (the central limit theorem, next topics).

![The 68-95-99.7 rule of the normal distribution](/lessons/stats-distributions/normal-68-95-997.svg)

**The 68–95–99.7 rule** for normal data:

| Range | Share of values |
|---|---|
| μ ± 1σ | about 68% |
| μ ± 2σ | about 95% |
| μ ± 3σ | about 99.7% |

Example: delivery times are roughly normal with mean 30 and SD 5 minutes. About 95% of orders take 20–40 minutes, so only about 2.5% take more than 40 minutes. The rule only works for roughly normal data; for right-skewed delivery times, far more than 2.5% may exceed mean + 2σ.

## 4. Percentiles

The **p-th percentile** is the value below which p% of the data falls. P50 is the median; P90 = 45 minutes means 90% of orders are delivered within 45 minutes.

```python
df["minutes"].quantile([0.5, 0.9, 0.99])
```

- Percentiles describe skewed data honestly, which is why service-level targets are written as "P90 under 45 minutes", not as an average.
- Do not confuse a **percentile** (a value) with a **percentage** (a share).
- High percentiles (P99) need many observations to be stable; with 30 orders, P99 is basically the maximum.

## Key takeaways

- Always look at the distribution (histogram or percentiles) before summarising.
- Right-skewed business data: prefer the median and percentiles to the mean.
- The 68–95–99.7 rule applies only to roughly normal data.
- Bins: decide which side includes the edge, and keep empty bins.
