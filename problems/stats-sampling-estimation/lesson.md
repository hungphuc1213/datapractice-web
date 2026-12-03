# Sampling & Estimation

You rarely see every customer or every future order. You see a **sample** and estimate the **population** from it. This topic is about how far an estimate can be trusted.

## 1. Population, sample, statistic

- **Population**: everything you want to describe (all customers, all orders this year).
- **Sample**: the part you actually observed.
- A **parameter** describes the population (true AOV μ); a **statistic** is computed from the sample (sample mean x̄) and estimates it.

## 2. Sampling methods and bias

| Method | How | Note |
|---|---|---|
| Simple random sample | Every unit has the same chance | The reference method |
| Stratified | Random sample inside each group (city, tier) | Guarantees small groups are represented |
| Cluster | Pick whole groups at random (some stores), use everyone in them | Cheaper, less precise |
| Convenience | Whoever is easy to reach | Usually biased |

**Sampling bias** happens when the way you collect data favours some units: a satisfaction survey sent only to users who opened a push notification misses unhappy users who muted the app. A bigger biased sample does not fix the bias; it only makes the wrong answer look more precise.

## 3. Sampling variability and the central limit theorem

Draw many samples of size n and the sample means differ from one sample to the next. The **central limit theorem (CLT)** says that, for reasonably large n (often 30+, more for very skewed data), the distribution of the sample mean is approximately **normal**, centred on μ, even when the data itself is skewed.

![Central limit theorem: means of samples are near-normal](/lessons/stats-sampling-estimation/clt.svg)

## 4. Standard error

The spread of the sample mean across samples is the **standard error**:

SE = s / √n

- It shrinks with √n: four times more data halves the SE.
- For a proportion p (conversion rate): SE = √(p(1 − p) / n), where n counts the trials (sessions), not the days.

```python
se = df["amount"].std() / np.sqrt(len(df))
```

## 5. Confidence intervals

A 95% confidence interval for a mean (large sample):

![What a 95% confidence interval means](/lessons/stats-sampling-estimation/ci-coverage.svg)

x̄ ± 1.96 × SE

Example: n = 100 orders, mean 250k, SD 50k → SE = 5k → 95% CI = 240.2k to 259.8k.

**Correct interpretation**: if we repeated the sampling many times and built an interval each time, about 95% of those intervals would contain the true mean. It is **not** "95% of orders fall in this range" (that would be a range for individual values, much wider) and not "the true mean has a 95% chance of moving inside the interval".

What makes an interval wider:

- a smaller sample (larger SE);
- more variable data (larger SD);
- a higher confidence level (99% uses 2.58 instead of 1.96).

The interval's **width** is 2 × 1.96 × SE; the **margin of error** is half of it.

## 6. Reporting estimates

Write "AOV 250k (95% CI 240k–260k, n = 100)" instead of "AOV 250k". Two channels whose intervals overlap heavily are not clearly different yet; the next topic shows how to test that properly.

## Key takeaways

- Random, representative samples matter more than big samples.
- SE = s / √n for means and √(p(1 − p) / n) for proportions.
- 95% CI ≈ estimate ± 1.96 × SE; report it with every estimate based on a sample.
