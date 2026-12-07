# From Goals to Metrics

Most bad metrics come from skipping a step: someone asks "can you pull the payment numbers?", the analyst pulls a dozen charts, and nobody makes a decision. Good analysts start from the **decision**, translate it into a **question**, and only then choose the metrics and the data. This topic gives you a repeatable path from a vague goal to 3-5 well-defined KPIs.

## 1. Start from the decision, not the data

Before opening a database, write down three things:

| Item | Question | Example |
|---|---|---|
| Stakeholder | Who will use the answer? | Head of Payments |
| Decision | What will they decide with it? | Which payment-failure fix to build first next sprint |
| Deadline | When is it needed? | Sprint planning on Monday |

If you cannot name the decision, the request is not ready. Ask: *"What will you do differently depending on the answer?"*

### Sharpen the question with 5W1H

| | Vague | Sharpened |
|---|---|---|
| What | "Look at payments" | Card payment failure rate |
| Who | | Android users on app version 5.x |
| When | | Last 14 days vs the 14 days before |
| Where | | Checkout screen, by bank |
| Why | | Failure rate rose from 1.8% to 2.6% |
| How | | Break down by error code and bank, rank by number of failed payments |

Result: *"Why did card payment failures on Android rise from 1.8% to 2.6% in the last 14 days, and which error code and bank account for most of the increase?"*

## 2. Goal → Question → Metric (GQM)

GQM is a classic way to connect goals with metrics:

![Goal → question → metric](/lessons/kpi-goals-to-metrics/goal-question-metric.svg)

1. **Goal**: what the business wants to achieve. *Make checkout effortless.*
2. **Questions**: what you need to know to judge progress. *Do payments succeed? Are they fast? Do users need to retry?*
3. **Metrics**: the numbers that answer each question. *Success rate; median time to pay; retries per completed payment.*

Then add the two steps that turn metrics into something usable:

4. **Data**: where each metric comes from and at what grain (payment logs, one row per attempt; app events, one row per screen view).
5. **Evaluation**: how you will judge the number (target, last period, benchmark, segment comparison).

## 3. Write objectives as "[action] evidenced by [metric]"

A compact template for measurable goals:

> *Make checkout effortless*, **evidenced by** *a payment success rate of at least 98.5% and a median time-to-pay under 20 seconds by the end of Q3.*

If you cannot finish the sentence with a metric and a number, the goal is not yet measurable.

## 4. The seven steps from goal to KPI

1. **Clarify the business goal and its owner.** One goal, one accountable person.
2. **List the user behaviours** that would show the goal is met. "Users pay without retrying", "users pay with a new method".
3. **Brainstorm candidate metrics** for each behaviour. Be generous: 10-15 candidates is normal.
4. **Select 3-5** using the criteria in section 5.
5. **Define each one precisely**: numerator, denominator, grain, time window, filters (next topics).
6. **Check the data**: does it exist, is it complete, is it reliable enough? A metric you cannot compute is a wish.
7. **Set targets and a review rhythm**: baseline, target, thresholds, owner, frequency.

![Seven steps from goal to KPI](/lessons/kpi-goals-to-metrics/seven-steps.svg)

## 5. Selecting 3-5 metrics from many candidates

Score candidates on these criteria and keep the best:

| Criterion | Question |
|---|---|
| Relevance | Does it move when the goal is (or is not) achieved? |
| Coverage | Together, do the chosen metrics cover volume, quality and speed? |
| Actionability | Does someone know what to do when it moves? |
| Data availability | Can we compute it reliably today? |
| Independence | Does it add information, or does it always move with another metric? |

Drop duplicates (two metrics that are always 95% correlated), vanity counts, and metrics nobody owns.

## 6. Metric trees

A metric tree breaks a goal into components until each leaf is measurable and ownable.

```
Goal: easier payments
├── Reliability: success rate
│   ├── by payment method (card, bank, wallet balance)
│   └── by device / app version
├── Speed: median time to pay
└── Effort: retries per completed payment, steps in checkout
```

For KPIs that are products of components, the tree can be **multiplicative**:

```
Revenue = Sessions × Conversion rate × AOV
          │          │                 └── items per order × price per item
          │          └── by device, by traffic source
          └── by channel (organic, paid, referral)
```

The tree shows where a change can come from and which team owns each branch. You will use the same tree later to explain why a KPI moved.

## 7. Common mistakes

- Starting from the data that is easy to pull instead of the decision.
- Tracking 15 metrics for one goal: none of them gets attention.
- Metrics that measure activity ("number of campaigns launched") instead of outcomes.
- Skipping step 6 and discovering in the review that the data does not exist.

## Key takeaways

- Start from the stakeholder, the decision and the deadline; sharpen the question with 5W1H.
- Goal → Questions → Metrics → Data → Evaluation.
- Write objectives as "[action] evidenced by [metric + number + deadline]".
- Follow the seven steps; keep 3-5 metrics that are relevant, actionable, available and independent.
- Use metric trees to make gaps, overlaps and owners visible.
