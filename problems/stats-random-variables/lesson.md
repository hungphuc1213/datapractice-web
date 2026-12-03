# Random Variables & Common Distributions

A **random variable** is a number whose value depends on chance: the number of orders in the next hour, the profit of a customer who received a voucher, the delivery time of the next order. A handful of standard distributions describe most of them.

## 1. Discrete vs continuous

| Type | Values | Examples |
|---|---|---|
| **Discrete** | Countable (0, 1, 2…) | Orders per hour, conversions out of 20 visitors |
| **Continuous** | Any value in a range | Delivery time, revenue, weight |

A discrete variable has a probability for each value; a continuous variable has probabilities for ranges ("between 20 and 30 minutes").

## 2. Expected value and variance

The **expected value** is the long-run average of a random variable:

E[X] = Σ x × P(X = x)

A voucher campaign: 15% of targeted customers redeem and buy (profit +80k), 25% redeem without extra profit (−20k, the voucher cost), 60% ignore it (0). Expected profit per customer = 0.15 × 80 + 0.25 × (−20) + 0.60 × 0 = **7k**. Negative outcomes must stay in the sum; leaving them out makes every campaign look better.

The **variance** Var(X) = E[(X − E[X])²] measures how much single outcomes swing around that average; two campaigns with the same expected value can carry very different risk.

## 3. Bernoulli

One yes/no trial with probability p of "yes": a user clicks or not, a payment succeeds or not. Mean p, variance p(1 − p).

## 4. Binomial

The number of "yes" in **n independent trials** with the same p. Example: 20 visitors, each converts with p = 0.1.

![Binomial distribution and a tail probability](/lessons/stats-random-variables/binomial.svg)

P(X = k) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ   mean = np   variance = np(1 − p)

P(at least 3 conversions) = 1 − P(0) − P(1) − P(2) ≈ **0.323**. Expected conversions = 20 × 0.1 = 2.

```python
from math import comb
sum(comb(20, k) * 0.1**k * 0.9**(20 - k) for k in range(3))   # P(X <= 2) ≈ 0.677
```

## 5. Poisson

The number of events in a fixed interval when events happen independently at an average rate λ: orders per hour, support tickets per day, app crashes per week.

![Poisson distribution: probability of exceeding capacity](/lessons/stats-random-variables/poisson.svg)

P(X = k) = e^(−λ) λᵏ / k!   mean = variance = λ

With λ = 4 orders per hour, P(more than 6 orders) = 1 − P(X ≤ 6) ≈ **0.11**: plan staff for about one busy hour in nine. If the variance in your data is much larger than the mean, events are not independent (bursts, promotions) and Poisson underestimates the peaks.

## 6. Normal

The continuous bell curve with mean μ and SD σ (see the Distributions topic). It describes many measurements and, crucially, the distribution of **sample means** (central limit theorem, next topic). A binomial with large n is also close to normal, which is why z-tests work for conversion rates.

## Choosing a distribution

| Question | Distribution |
|---|---|
| Did this one user convert? | Bernoulli |
| How many of n users convert? | Binomial |
| How many events happen in an hour / day? | Poisson |
| A measurement or an average of many values | Normal |

## Key takeaways

- E[X] = Σ x × P(x): compare options by expected value, and keep losses in the sum.
- Binomial counts successes in n trials; Poisson counts events in an interval.
- Each distribution rests on assumptions (independence, constant rate); check them against the data.
