# Probability Basics

Probability is the language of uncertainty: the chance a customer buys again, that a payment fails, that an alert is a real fraud. Analysts mostly estimate probabilities from data as **counts / total**, so the key skill is choosing the right total.

## 1. Events and the sample space

- The **sample space** is the set of all possible outcomes (every customer, every session).
- An **event** is a subset of it ("the customer ordered twice or more").
- P(A) = outcomes in A / all outcomes, between 0 and 1.
- **Complement**: P(not A) = 1 − P(A).

Choosing the sample space is half the work. "Repeat purchase rate" divided by the number of **orders** instead of the number of **customers** answers a different question.

## 2. Addition rule

P(A or B) = P(A) + P(B) − P(A and B)

![The addition rule on a Venn diagram](/lessons/stats-probability/venn-addition.svg)

Subtract the overlap so it is not counted twice. If 30% of users pay by card, 50% by e-wallet and 10% used both this month, then 30 + 50 − 10 = 70% used at least one of them. For events that cannot happen together (**mutually exclusive**), the overlap is 0.

## 3. Conditional probability

P(A | B) is the probability of A **among the cases where B happened**:

P(A | B) = P(A and B) / P(B)

From a table of sessions:

| | Purchased | Did not purchase | Total |
|---|---|---|---|
| Saw promo | 10 | 40 | 50 |
| No promo | 9 | 141 | 150 |
| Total | 19 | 181 | 200 |

- P(purchase | promo) = 10 / 50 = 0.20 (divide by the **row** total).
- P(promo | purchase) = 10 / 19 ≈ 0.53 (divide by the **column** total).

These two numbers answer different questions and are often confused. "53% of buyers saw the promo" does not mean the promo converts 53% of people.

```python
df.groupby("saw_promo")["purchased"].mean()      # P(purchase | group)
pd.crosstab(df["saw_promo"], df["purchased"], normalize="index")
```

## 4. Independence and the multiplication rule

A and B are **independent** when knowing one does not change the other: P(A | B) = P(A), equivalently P(A and B) = P(A) × P(B).

Example: P(buys coffee) = 0.3, P(morning visit) = 0.5, P(both) = 0.15 = 0.3 × 0.5, so in this data buying coffee is independent of the time of day. If P(both) were 0.25, morning visitors would buy coffee more often.

## 5. Bayes' rule

Bayes' rule turns P(B | A) into P(A | B):

![Bayes' rule with natural frequencies](/lessons/stats-probability/bayes-tree.svg)

P(A | B) = P(B | A) × P(A) / P(B)

A fraud model flags 95% of frauds and wrongly flags 5% of normal transactions; 1% of transactions are fraud. What share of flagged transactions are fraud?

- Real frauds flagged: 1% × 95% = 0.95% of all transactions.
- Normal transactions flagged: 99% × 5% = 4.95%.
- P(fraud | flagged) = 0.95 / (0.95 + 4.95) ≈ **16%**.

When the event is rare (low **base rate**), most alerts are false even for an accurate model. Ignoring the base rate is a common reasoning error.

## 6. Common fallacies

- **Gambler's fallacy**: "five failed payments in a row, so the next will succeed". Independent events have no memory.
- **Base rate neglect**: judging P(A | B) from P(B | A) alone, as in the fraud example.
- **Confusing P(A | B) and P(B | A)**: "most buyers saw the ad" is not "the ad makes most people buy".

## Key takeaways

- Probability from data = count of the event / count of the right sample space.
- P(A | B) divides by B's total; check which total the question is about.
- Rare events: always combine the test's accuracy with the base rate (Bayes).
