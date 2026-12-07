# Data & the Data-Driven Business

Every app tap, card payment and delivery scan leaves a record. A data analyst's job is to turn those records into decisions. This lesson sets up the vocabulary used in the whole course: data, information, insight, data-driven decisions and data maturity.

## 1. Data, information, insight

The three words are often mixed up, but they are three different levels.

![From data to information, insight and action](/lessons/fnd-data-driven/dikw.svg)

| Level | What it is | Example (a coffee chain) |
|---|---|---|
| **Data** | Raw facts, recorded as they happen, with no context | `order_id=8812, store=Q1, item=latte, price=55000, time=08:03` |
| **Information** | Data that has been organised, summarised or put in context | "Store Q1 sold 1,240 lattes last week, 18% fewer than the week before" |
| **Insight** | An explanation of *why* plus *what it means* for a decision | "Q1 sales fell because the office building next door moved to remote Fridays; move the Friday morning promo to Tuesday morning, when offices are still full" |

A quick test: information answers **what happened**. An insight also answers **why** and **so what**: someone can act on it.

> An insight is not a bigger number. "Revenue is 2.4 billion VND" is information. "Revenue is up only because of one large B2B order; retail customers are buying less" is an insight.

## 2. Data-driven decisions

A company is **data-driven** when important decisions are made from evidence instead of only intuition, seniority or the loudest voice in the room. It does not mean "ignore experience". It means:

1. State the decision and the question clearly ("Should we open a second store in Thu Duc?").
2. Agree on which numbers would change the answer (foot traffic, rent, sales of similar stores).
3. Look at the data, check it is reliable, then decide.
4. Measure the result afterwards and learn from it.

The opposite patterns are common:

- **HiPPO** (Highest Paid Person's Opinion): the boss decides, data is pulled later to justify it.
- **Data theatre**: dashboards everywhere, but nobody changes a decision because of them.
- **Analysis paralysis**: waiting for perfect data before deciding anything.

## 3. Data maturity

Data maturity describes how well a company uses data. A simple five-stage ladder:

![The data maturity ladder](/lessons/fnd-data-driven/maturity.svg)

| Stage | Typical signs |
|---|---|
| 1. **Ad hoc** | Data lives in personal Excel files; numbers differ between teams; reports are made by hand when someone asks. |
| 2. **Reporting** | Regular weekly / monthly reports exist, mostly describing what happened. |
| 3. **Centralised** | A data warehouse is the single source of truth; KPIs have agreed definitions; self-service dashboards. |
| 4. **Analytical** | Teams explain *why* metrics move, run A/B tests and segment customers. |
| 5. **Data-driven culture** | Data is part of every decision; predictive models and automation are used in daily operations. |

A small shop can stay at stage 1 or 2 and be fine. A fintech app with millions of users cannot: one wrong definition of "active user" can mislead every team.

## 4. Why this matters for an analyst

- You will often receive questions phrased as data requests ("Pull me the sales by store"). Your value is turning them into information and then insight.
- Knowing the company's maturity tells you what to expect: at stage 1 you will spend most of your time cleaning and reconciling numbers; at stage 4 you will spend more time on experiments and explanations.

## Key takeaways

- Data = raw facts; information = organised data; insight = why + so what.
- Data-driven means decisions are tied to evidence agreed in advance, then measured afterwards.
- Data maturity goes from ad hoc spreadsheets to a data-driven culture; each stage changes what an analyst does all day.
