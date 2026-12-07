# Metric, KPI & OKR

Every dashboard is a list of numbers, but very few of them deserve a place in a management meeting. Before computing anything, an analyst needs a precise vocabulary: what is a metric, when does it become a KPI, and how does an OKR use KPIs to drive change. This topic builds that vocabulary and the habits that come with it.

## 1. Three terms that are often mixed up

| Term | Definition | What makes it one | Example (e-wallet) |
|---|---|---|---|
| **Metric** | Any quantity you can measure consistently | A formula and a data source | App opens per day, average session length, number of linked bank cards |
| **KPI** (Key Performance Indicator) | A metric chosen to track a **key** business goal | Tied to a goal **+ an owner + a target + a review cadence** | Monthly payment success rate ≥ 98.5%, owned by the Payments team, reviewed weekly |
| **OKR** (Objectives and Key Results) | A goal-setting method for a fixed period (usually a quarter) | 1 qualitative **Objective** + 2-4 measurable **Key Results** with deadlines | See below |

![Metric, KPI and OKR](/lessons/kpi-metric-kpi-okr/metric-kpi-okr.svg)

**Every KPI is a metric, but only a few metrics are KPIs.** A company may track hundreds of metrics and still run on 10-15 KPIs.

### An OKR, written properly

> **Objective:** Make the payment flow reliable enough that users never need to retry.
> - **KR1:** Raise the payment success rate from 98.0% to 99.0% by 31 Dec.
> - **KR2:** Cut payment-failure support tickets by 30% versus Q3.
> - **KR3:** Keep p95 payment processing time under 3 seconds every week of the quarter.

The objective says **where** we want to go, in words that people remember. The key results say **how we will know** we got there: each one has a metric, a baseline, a target and a deadline.

### KPI vs key result

| | KPI | Key result |
|---|---|---|
| Purpose | Monitor the health of the business continuously | Drive a specific **change** in one period |
| Lifetime | Stays as long as the business model does | Ends with the quarter |
| Typical form | "Success rate ≥ 98.5%" | "Success rate from 98.0% to 99.0% by 31 Dec" |

A KPI that drifts below its threshold often becomes next quarter's key result.

### Key result vs initiative

A key result measures an **outcome**; an initiative is the **work** you do to reach it. "Launch automatic retry for failed card payments" is an initiative. "Success rate from 98.0% to 99.0%" is the key result it is meant to move. If a KR can be ticked off as "done" without any number changing, it is an initiative in disguise.

## 2. Anatomy of a KPI

A number becomes a KPI only when all of these are written down:

| Field | Example |
|---|---|
| Name | Payment success rate |
| Business meaning | Share of payment requests that complete without error |
| Formula | Successful payment requests / all payment requests (retries of the same request counted once) |
| Grain and window | Per day; reported monthly |
| Owner | Head of Payments |
| Target and thresholds | ≥ 98.5% (green), 97.5-98.5% (amber), < 97.5% (red) |
| Review cadence | Daily alert, weekly review |
| Source | `payments` table, status field |

Without an owner, nobody acts when the number turns red. Without a target, nobody knows whether 97.9% is good or bad.

## 3. What makes a good metric

1. **Understandable**: anyone in the room can explain it in one sentence.
2. **Comparable**: across time, segments and against a target. Ratios (conversion 3.2%) compare better than raw counts (320 orders), because counts grow with traffic.
3. **Actionable**: when it moves, someone knows what to investigate or change.
4. **Sensitive but not noisy**: it reacts to real changes within the review period without jumping every day for no reason.
5. **Hard to game**: improving the number should require improving the business.

> **Goodhart's law:** *when a measure becomes a target, it ceases to be a good measure.* If call-centre agents are judged on average call duration, they hang up early and customers call back. Pair every target with a metric that would expose gaming (see guardrail metrics in the next topic).

## 4. SMART goals

Goals built on metrics should be **SMART**:

| Letter | Meaning | Check question |
|---|---|---|
| S | Specific | Is it clear *what* will change and for *whom*? |
| M | Measurable | Is there a metric and a number? |
| A | Achievable | Is the target realistic given the baseline and resources? |
| R | Relevant | Does it serve a company priority? |
| T | Time-bound | Is there a deadline? |

| Weak goal | Problem | SMART version |
|---|---|---|
| Improve the app | Not S, M or T | Raise D7 retention of new users from 22% to 26% by 30 Sep |
| Grow revenue a lot | Not M, not T | Grow monthly GMV from 40B to 46B VND by Q4 |
| Reach 100% success rate | Not A | Raise success rate from 98.0% to 99.0% this quarter |

## 5. Leading and lagging indicators

- **Lagging** indicators report results after they happen: revenue, churn, quarterly NPS. They are what management ultimately cares about, but by the time they move it is too late to react.
- **Leading** indicators move earlier and predict the lagging ones: trial sign-ups, activation rate, add-to-cart rate, number of qualified leads. They are easier to act on.

![Leading vs lagging indicators](/lessons/kpi-metric-kpi-okr/leading-lagging.svg)

They form a chain: **qualified leads (leading) → trials → paid conversions → revenue (lagging)**. A good dashboard pairs each lagging KPI with one or two leading indicators, so a drop is visible weeks before it reaches revenue.

Whether a metric is leading or lagging is **relative**: conversion is leading for revenue but lagging for a landing-page test.

## 6. Input and output metrics

- **Output** metrics are results the team cannot move directly: revenue, market share.
- **Input** metrics are levers the team controls: number of merchants onboarded, page load time, share of orders delivered on time.

Teams should be accountable for inputs they control and watch outputs to confirm the inputs matter.

## 7. Vanity vs actionable metrics

**Vanity metrics** look impressive but rarely change a decision: total registered users since launch, total downloads, page views. They are usually **cumulative**, so they only go up.

**Actionable metrics** are tied to behaviour, are normalised by time or by user, and can go down: weekly active users, % of new users completing the first transaction within 7 days, revenue per active user.

Test: *"If this number doubled tomorrow, would we do anything differently?"* If not, it is probably vanity.

## 8. Common mistakes

- Calling every metric a KPI, so the dashboard has 40 "key" numbers and no focus.
- KPIs without an owner or target ("we track it but nobody acts").
- Key results that are tasks ("launch feature X") instead of outcomes.
- Choosing a metric that can rise while the business gets worse (Goodhart).
- Reporting only lagging indicators and discovering problems a month late.

## Key takeaways

- Metric ⊃ KPI. A KPI = metric + key goal + owner + target + cadence.
- OKR = qualitative objective + 2-4 measurable, time-bound key results; key results measure outcomes, not tasks.
- Good metrics are understandable, comparable, actionable and hard to game; write goals SMART.
- Pair lagging KPIs with leading indicators; hold teams to input metrics they control.
- Drop vanity metrics from decision dashboards.
