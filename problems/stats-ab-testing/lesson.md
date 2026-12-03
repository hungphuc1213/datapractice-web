# Applied A/B Testing

An **A/B test** (randomised controlled experiment) is the most reliable way to know whether a change causes an improvement: users are split at random between the current version (A, **control**) and the new one (B, **treatment**), so the only systematic difference between the groups is the change itself.

## 1. The steps of an A/B test

1. **Hypothesis and metric**: "The one-page checkout increases the payment conversion rate." Choose one **primary metric** and the **guardrail metrics** that must not get worse (refund rate, page load time, support tickets).
2. **Minimum detectable effect (MDE)**: the smallest improvement worth shipping, for example +1 percentage point.
3. **Sample size and duration**: compute how many users each group needs, then run for whole weeks to cover weekday / weekend behaviour.
4. **Randomise and run**: assign users (not sessions) at random; do not change the test midway.
5. **Check the data**: sample ratio mismatch (a planned 50/50 split that came out 45/55 signals a bug), tracking errors.
6. **Analyse**: effect size, confidence interval, p-value, guardrails.
7. **Decide and document**: roll out, iterate or stop, and record what you learned.

![The steps of an A/B test](/lessons/stats-ab-testing/ab-flow.svg)

## 2. Uplift

With conversion rates cr_A = 5.0% and cr_B = 6.0%:

![Reading an A/B result with confidence intervals](/lessons/stats-ab-testing/ab-result.svg)

- **absolute difference**: 6.0 − 5.0 = **1.0 percentage point**;
- **relative uplift**: (6.0 / 5.0 − 1) × 100 = **+20%**.

Always say which one you report; "+20%" and "+1 point" describe the same result.

## 3. Significance: the two-proportion z-test

Under H0 both variants share one conversion rate, estimated by the **pooled** rate p̂ = all conversions / all users:

z = (cr_B − cr_A) / √(p̂ (1 − p̂) (1/n_A + 1/n_B))

|z| > 1.96 means p < 0.05 (two-sided). Example: 2,000 users per group, 5.0% vs 6.0% → p̂ = 5.5%, z ≈ 1.39, **not significant**: a 20% relative uplift on this sample could still be noise.

```python
g = df.groupby("variant")["converted"].agg(["count", "sum"])
```

## 4. Sample size

Rule of thumb for comparing two proportions at α = 5% (two-sided) and 80% power:

n per group ≈ (1.96 + 0.84)² × (p_A(1 − p_A) + p_B(1 − p_B)) / (p_B − p_A)²

From 5% to 6%: n ≈ 7.84 × (0.0475 + 0.0564) / 0.0001 ≈ **8,150 users per group**. Halving the MDE roughly quadruples the sample size, so decide the MDE with the business before the test.

## 5. Guardrail metrics and the decision

A variant can win on the primary metric and still be a bad idea: a checkout that converts more but doubles refunds loses money. Write the decision rule in advance, for example:

> Roll out if conversion improves significantly (z > 1.96) **and** the refund rate does not rise by more than 10%; otherwise hold.

## 6. Common pitfalls

- **Peeking**: checking every day and stopping as soon as p < 0.05 inflates false positives far above 5%. Fix the sample size or use a method built for sequential testing.
- **Averaging daily rates** instead of dividing totals.
- **Too many metrics or segments**: test 20 segments and about one will look "significant" by chance.
- **Novelty effect**: users click a new design because it is new; run long enough for it to fade.
- **Network effects**: in marketplaces or social apps, treated users can affect control users.

## Key takeaways

- Randomisation is what lets an A/B test show causation.
- Report the relative uplift **and** the absolute difference, with a z-test or CI.
- Plan the sample size from the MDE; do not peek and stop early.
- Decide with the primary metric and the guardrails together.
