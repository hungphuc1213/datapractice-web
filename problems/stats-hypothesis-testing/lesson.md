# Hypothesis Testing

Store A's AOV is 254k and store B's is 244k. Is A really better, or is the gap just sampling noise? A **hypothesis test** answers that question in a disciplined way.

## 1. Null and alternative hypotheses

- **H0 (null)**: no effect, no difference. "mean_A = mean_B", "the new checkout does not change conversion".
- **H1 (alternative)**: the effect you want to detect. "mean_A ≠ mean_B" (two-sided) or "conversion_new > conversion_old" (one-sided).

Write H0 and H1 **before** looking at the result, as statements about the population, with a measurable metric.

## 2. p-value and significance level

The **p-value** is the probability of seeing a difference at least as large as the one observed **if H0 were true**.

![p-value and the rejection region](/lessons/stats-hypothesis-testing/p-value.svg)

- Small p-value → the data would be surprising under H0 → reject H0.
- The **significance level α** (usually 0.05) is the threshold chosen in advance: reject H0 when p < α.

What a p-value is **not**:

- not the probability that H0 is true;
- not the size or importance of the effect: with huge samples a tiny, useless difference becomes "significant";
- p = 0.06 is not "no effect"; it means the evidence is not strong enough at α = 0.05.

## 3. Type I and type II errors

| | H0 really true | H0 really false |
|---|---|---|
| Reject H0 | **Type I error** (false positive), probability α | Correct |
| Keep H0 | Correct | **Type II error** (false negative), probability β |

![Type I and type II errors](/lessons/stats-hypothesis-testing/type-i-ii.svg)

- Type I: launching a feature that does nothing.
- Type II: missing a real improvement, usually because the sample was too small.
- **Power** = 1 − β, the chance of detecting a real effect of a given size. Larger samples give more power.

## 4. t-test: comparing two means

For two independent groups, **Welch's t-test** does not assume equal variances:

t = (x̄_A − x̄_B) / √(s²_A / n_A + s²_B / n_B)

with Welch's degrees of freedom. For large samples, |t| > 1.96 corresponds roughly to p < 0.05 (two-sided).

```python
a = df.loc[df["store"] == "A", "amount"]
b = df.loc[df["store"] == "B", "amount"]
t = (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))
```

## 5. Chi-square test: are two categories related?

Use the **chi-square test of independence** for two categorical variables (channel × payment method). Compare observed counts O with the counts expected if the variables were independent: E = row total × column total / grand total.

χ² = Σ (O − E)² / E

Example: App users pay 30 by card and 70 by wallet; Web users pay 60 by card and 40 by wallet. Expected counts are 45 / 55 in each row, so χ² = 2 × 15²/45 + 2 × 15²/55 ≈ **18.2**. With 1 degree of freedom the 5% critical value is 3.84, so channel and payment method are related.

## 6. From test result to business conclusion

1. State H0 / H1 and α before the test.
2. Run the test, report the effect size **and** the uncertainty (difference, CI, p-value).
3. Translate: "B's AOV is 10k higher, but the difference is not statistically significant (p = 0.39); collect two more weeks before deciding".

## Key takeaways

- H0 is "no difference"; a small p-value is evidence against it, not proof of a large effect.
- Type I = false alarm (α), type II = missed effect (β); sample size controls power.
- t-test compares means; chi-square tests whether two categorical variables are related.
