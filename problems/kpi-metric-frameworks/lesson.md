# Metric Frameworks: North Star & Guardrails

A growing company tracks hundreds of metrics. Without structure, every team optimises its own number and the numbers pull in different directions. Metric frameworks organise them into a hierarchy: **one** metric that expresses the value the company creates, a handful of **input metrics** that teams can move, and **guardrails** that stop anyone from winning by breaking something else.

## 1. North Star Metric (NSM)

The North Star is the single metric that best captures the **value customers get** from the product and that leads to long-term revenue.

![North Star, input and guardrail metrics](/lessons/kpi-metric-frameworks/north-star.svg)

| Product | North Star | Why not revenue? |
|---|---|---|
| E-wallet | Successful payments per monthly active user | Revenue can rise from fee increases while usage falls |
| Video streaming | Weekly hours watched by paying subscribers | Watching is the value; revenue follows renewals |
| Food delivery | Orders delivered on time per week | On-time delivery is what customers pay for |
| Language-learning app | Weekly learners completing 3+ lessons | Completed lessons = learning, which drives renewals |
| B2B SaaS | Weekly active teams using the core feature | A paid seat that nobody uses will churn |

### Criteria for a good North Star

1. **Expresses customer value**: it goes up when customers get more of what they came for.
2. **Leads revenue**: historically, when it rises, revenue rises a few months later.
3. **Measurable often**: at least weekly, so teams see the effect of their work.
4. **Influenced by many teams**: product, engineering, marketing and operations can all move it.
5. **Hard to inflate without value**: see the stress test in section 6.

Revenue is usually **not** the North Star: it is the outcome of value, not the value itself. It stays a key financial KPI next to the NSM.

## 2. Input metrics and the metric tree

The North Star is too broad for one team to own, so it is decomposed into **input metrics**. A common decomposition uses four dimensions:

| Dimension | Question | E-wallet example |
|---|---|---|
| Breadth | How many users get value? | Monthly transacting users |
| Depth | How much value per user? | Payment categories used per user |
| Frequency | How often? | Payments per transacting user per month |
| Efficiency / quality | How well? | Payment success rate, time to pay |

Drawn as a tree, the NSM sits at the root, input metrics below it, and each input has an owner:

```
Successful payments per MAU  (North Star)
├── Monthly transacting users        → Growth team
├── Payments per transacting user    → Product team
├── Merchants accepting the wallet   → Merchant team
└── Payment success rate             → Payments engineering
```

A good tree is **mathematically or causally linked**: if an input improves and everything else stays the same, the North Star must improve.

## 3. One Metric That Matters (OMTM)

For a short period (a sprint, a launch, a quarter) a team focuses on **one** metric that reflects its current bottleneck. During onboarding work it may be activation rate; after a pricing change, trial-to-paid conversion.

| | North Star | OMTM |
|---|---|---|
| Scope | Whole company | One team |
| Lifetime | Years | Weeks to a quarter |
| Changes when | The business model changes | The bottleneck changes |

The OMTM is usually one of the input metrics in the North Star tree.

## 4. Guardrail (counter) metrics

Pushing one number can damage another. A **guardrail metric** must not get worse beyond an agreed limit while you optimise the main metric.

| Goal metric | Risky way to hit it | Guardrail |
|---|---|---|
| Sessions per user | More push notifications | Uninstall rate, notification opt-out rate |
| Orders | Deeper discounts | Gross margin per order |
| Delivery time | Riders rushing | Order accuracy, safety incidents |
| Support handle time | Agents closing tickets early | Ticket reopen rate, CSAT |
| Approval rate of loans | Looser credit checks | 30-day delinquency rate |

Ask: *"What could we break by hitting this goal?"* and measure that. Write guardrails with a threshold, e.g. "uninstall rate may not rise above 1.2% per week".

Guardrails are especially important in **A/B tests**: a variant that wins on conversion but raises refund rate is not a win.

## 5. Company → team metric hierarchy

| Level | Example | Reviewed |
|---|---|---|
| Company | North Star + 3-5 financial KPIs (revenue, margin, cash burn) | Monthly / quarterly |
| Product area | Input metrics (activation, frequency, success rate) | Weekly |
| Team | OMTM + guardrails + operational metrics | Daily / weekly |

Every team metric should be traceable upward: if you cannot explain how a team metric moves an input metric, it is probably a vanity metric for that team.

## 6. Stress-testing a North Star

Before adopting a North Star, ask:

- **Can it rise while customers are worse off?** "Daily app opens" rises with annoying notifications; "minutes watched" rises with aggressive autoplay.
- **Does it lead revenue in our own data?** Check the correlation over past months, with a lag.
- **Can teams influence it within a quarter?** If not, it will not guide daily work.
- **Is it a count that only grows?** "Total registered users" is vanity, not a North Star.

A North Star that can be gamed without creating value is the wrong one.

## 7. Common mistakes

- Picking revenue or total users as the North Star.
- Many "North Stars" (one per department): that is a list of KPIs, not a North Star.
- Input metrics that are not linked to the North Star.
- Optimising a metric without guardrails, then discovering the damage a quarter later.

## Key takeaways

- One North Star that expresses customer value and leads revenue; revenue stays as a financial KPI.
- Decompose it into input metrics (breadth, depth, frequency, quality), each with an owner.
- OMTM = the focus metric for a team's current bottleneck; it changes as the bottleneck changes.
- Every growth goal needs guardrails with explicit thresholds.
- Stress-test the North Star: can it go up while value goes down?
