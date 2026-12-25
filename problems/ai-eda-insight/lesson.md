# EDA and insight with AI

After a new checkout page goes live, an AI assistant writes: "Conversion went up on both desktop and mobile, the project is a success." In the same week, total orders per 100 sessions went down. Both statements are true, and anyone who reads only the summary could easily make the wrong decision.

This lesson shows you how to use AI for ideas while exploring data, explain numbers that seem to contradict each other, find where a change comes from, and write conclusions that go no further than the data allows.

## Ask AI for hypotheses you can test

AI is very good at suggesting directions you had not considered, but it does not know which one is right. A vague question returns a list of causes that all sound plausible:

```prompt-bad
Why did our conversion fall?
```

Tell the AI which data you have, and ask for a way to disprove each hypothesis:

```prompt-good
Context: conversion (orders / sessions) fell from 4.9% to 3.4% after the new checkout page went live on 1 June.
Available tables: sessions(device, source, landing_page, started_at), orders(session_id, amount, payment_method, status).
Task: list 6 hypotheses. For each one give: the data to look at, the result that would reject it, and the effort (low, medium, high).
Start with the cheapest to test. Do not say which one is true.
```

| Hypothesis | Look at | Rejected if |
|---|---|---|
| Visitors changed device | Share of sessions by device | The shares did not move |
| One payment method fails | Payment success by method | All methods are stable |
| A campaign brought curious visitors | Conversion by source | Conversion fell in every source |

The last column is the most valuable part. Without it, every chart seems to support your idea. When the condition is written down first, you know in advance which result would make you drop the hypothesis.

## Why does every group rise while the total falls?

| | Sessions before | CR before | Sessions after | CR after |
|---|---|---|---|---|
| Desktop | 8,000 | 6.0% | 4,000 | 6.5% |
| Mobile | 3,000 | 2.0% | 10,000 | 2.2% |
| Total | 11,000 | 4.9% | 14,000 | 3.4% |

![Mix effect: traffic moves to mobile](/lessons/ai-eda-insight/mix-effect.svg)

Desktop improved and mobile improved, yet the total dropped from 4.9% to 3.4%. The reason is that traffic moved to mobile, where conversion has always been lower. An effect caused by a change in composition is called a **mix effect**. When the total moves against every single group, it is known as Simpson's paradox.

To separate composition from performance, keep the old conversion rates and apply them to the new traffic: (4,000 × 6.0% + 10,000 × 2.0%) / 14,000 = 3.14%. Going from 4.91% to 3.14% is a loss of 1.77 points caused by the mix. Going from 3.14% to 3.43% is a gain of 0.29 points from better conversion. So the new page did help a little, but the shift to mobile hid it.

The example also shows that a total rate must be recalculated from orders and sessions, never averaged from the group rates:

```sql
SUM(orders) * 100.0 / SUM(sessions)   -- right
AVG(conversion_rate)                  -- wrong: ignores the size of the groups
```

## Where does the change come from?

When revenue moves, the next question is usually which group moved it. Calculate each group's contribution against the previous total:

```formula
Contribution of a group = (its value now − its value before) ÷ total before
```

![Contribution of each category](/lessons/ai-eda-insight/contribution.svg)

For example, June revenue is 10% higher than May:

| Category | May | June | Change | Contribution |
|---|---|---|---|---|
| Skincare | 500 | 620 | +120 | +12.0% |
| Make-up | 300 | 240 | −60 | −6.0% |
| Perfume | 200 | 200 | 0 | 0.0% |
| Gift sets (new) | 0 | 40 | +40 | +4.0% |
| Total | 1,000 | 1,100 | +100 | +10.0% |

If you only report "up 10%", you miss that make-up fell by 20%. The contributions add up exactly to the overall growth, which is also how you check that no group was left out.

If they do not add up, look at the join between the two months. An `INNER JOIN` drops both new categories and discontinued ones, so you need a `FULL JOIN` here.

Keep in mind that this calculation only tells you where the change sits. To learn why make-up fell, whether stock, a competitor or price, you need another analysis.

## Write no more than the data supports

AI tends to write more strongly than the numbers allow. Here are some common sentences and how to fix them:

| The AI writes | Problem | Better |
|---|---|---|
| "The campaign generated 12% more revenue" | Cause not proven | "Revenue was 12% higher during the campaign" |
| "Customers are very satisfied" | No number | "82% gave 4 stars or more (n = 640)" |
| "The South exploded by 300%" | Tiny sample | "From 2 to 8 orders, too few to conclude" |
| "Sales always rise in June" | One year of data | "Sales rose in June 2026. We have no other year to compare" |

A complete insight covers the finding, the evidence, what it means and the next step. Compare these two. "Mobile accounts for 71% of sessions" is only an observation. This is an insight:

> Mobile grew from 27% to 71% of sessions, but it converts at only a third of the desktop rate. Raising mobile conversion from 2.2% to 3% would add about 80 orders per 10,000 sessions. We suggest testing a one-page mobile checkout in July.

## Ask AI to challenge you

AI assistants tend to agree with the person asking. Before you present, ask yours to play a demanding reader:

```prompt-good
Act as a sceptical CFO. My conclusion: "The new checkout page works, conversion rose on each device."
Give the 3 strongest reasons why this could be wrong. For each one: the exact number you would ask me for.
Do not invent data, and do not be polite.
```

If there is a question you cannot answer yet, that is the next query to write.

## Exploring a new table

When you open a table for the first time, you can follow this order:

1. Check the size and grain: number of rows, unique key, period covered.
2. Look for gaps: NULL share per column, missing days.
3. Look at the distribution: minimum, median, maximum, 10 most common values.
4. Look at relationships: the metric by group and by week.
5. Write down three things that surprise you, then check them.

AI writes the first three steps very quickly. Just remind it not to interpret anything yet:

```prompt
Write the SQL for steps 1 to 3 on the table below, for PostgreSQL, one query per step.
Do not interpret anything: I will run the queries and send you the results.
[table definition]
```

> [!TRY]
>
> The assistant writes: "Average order value rose from 200 to 210 thousand, so the voucher worked." During the voucher period, orders fell from 1,000 to 700. What would you check first?

> [!ANSWER]
>
> Recalculate revenue first. It went from 200 million to 147 million, a drop of 26.5%.
>
> Average order value can rise simply because small orders disappear, for instance when the voucher requires a minimum spend. Next, look at the distribution of order values before and after, the number of customers, and whether the two periods cover the same weekdays.

## In short

AI gives you more ideas and the data helps you discard them. Calculate total rates from their components, and make sure contributions add up to the total change. When two things happen at the same time, all you know is that they happened together, not that one caused the other.
