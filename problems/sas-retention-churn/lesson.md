# Retention and churn

"We only lose 3% of our customers per month" sounds fine. After 12 months, however, 0.97 multiplied by itself twelve times is left, which is 69%. Almost a third of the customers are gone, and sales has to find that many new ones just to stand still.

In this lesson you learn to measure how many customers and how much money you keep, compare groups of customers at the same age, find the month in which customers usually leave, and recognise the signs before they cancel.

## Losing customers and losing revenue are two things

**Logo churn** is the share of customers who leave. **Revenue churn** is the share of revenue that leaves with them.

Suppose Nodara has 90 small customers who pay 1 million each and 10 large ones who pay 20 million each. The total MRR is 290 million.

| Who leaves | Logo churn | Revenue churn |
|---|---|---|
| 5 small customers | 5% | 5 / 290 = 1.7% |
| 1 large customer | 1% | 20 / 290 = 6.9% |

By the number of customers, the second month looks much better. By money it is the other way round. Report both. When many small customers leave, the reason is often the product or the price. The loss of one large customer usually has its own story, and you find it out with a phone call.

## NRR and GRR

Investors like to ask: if you stopped selling to new customers today, would revenue grow or shrink? Two metrics answer this. Take the customers of one year ago and look at what exactly this group pays today.

```formula
NRR = MRR of last year's customers today ÷ their MRR one year ago
GRR = like NRR, but each customer counts at most what they paid one year ago
```

![From last year's 100 million to NRR and GRR](/lessons/sas-retention-churn/nrr.svg)

In the picture the customers of last June paid 100 million. During the year 12 million was lost to customers who left, 3 million to lower plans, and 22 million was gained from customers who bought more. GRR is 85% and NRR is 107%.

An NRR above 100% means that customers buy more than the company loses. That is good news, but it can hide a problem. A GRR of 85% says that 15 of every 100 dong are gone, and in a year with less expansion this loss becomes visible. That is why the two numbers belong together.

The most common mistake is to put new customers in the numerator. Then the number is just ordinary revenue growth, and the customers look far more loyal than they are.

## Compare cohorts at the same age

A **cohort** is a group of customers who started in the same month. The table shows what percentage of each cohort still pays after each month.

![Retention table by cohort](/lessons/sas-retention-churn/cohort.svg)

Read along a row and you see how one cohort shrinks over time. Most customers leave in the first month, then the curve flattens. Read down a column and you compare cohorts at the same age. After one month, 80 to 82% of the January and February cohorts are left, but 88 to 90% from March on. March is also the month in which Nodara rebuilt its onboarding, so this is a good sign.

The empty cells at the bottom right are months that have not happened yet. Leave them empty and do not write 0%. With 0%, the newest cohort looks as if it had lost everybody.

## In which month do customers leave?

To answer this, each customer may only count for as long as you have observed them. A customer who joined two months ago cannot tell you anything about month three.

| Month | Customers observed | Left | Churn of the month | Still here since the start |
|---|---|---|---|---|
| 1 | 200 | 20 | 10% | 90% |
| 2 | 150 | 15 | 10% | 90% × 90% = 81% |
| 3 | 100 | 25 | 25% | 81% × 75% = 61% |

From month 1 to month 2 the number observed falls from 200 to 150: 20 customers left, and 30 have simply not been here for two months yet. This method is called **survival analysis**. Here it shows what the average churn hides: month three has a problem. It is also the month in which the introductory price of Nodara ends.

## See the signs early

Customers rarely complain before they cancel. Most of them just use the product less. These signs often appear a few weeks earlier:

| Sign | How to measure it |
|---|---|
| Much less usage | Actions of the last 4 weeks against the 4 weeks before |
| Fewer users | Active seats against paid seats |
| The person in charge has left | The administrator no longer logs in |
| Failed payments | The card has expired or is refused |

The last one deserves its own number. If 14 of 40 lost customers left only because a card had expired, that is **involuntary churn**: they never wanted to go. A reminder to update the card and a second attempt a few days later keep many of them.

Many companies combine the signs into a **health score**. Before you trust it, take the data of last year and check whether customers with a low score really left more often. And when you look for falling usage, start from the list of customers, because a customer who has gone completely silent has no row in the usage table.

```sql
SELECT a.account,
       COALESCE(SUM(u.actions), 0) AS recent_actions
FROM accounts a
LEFT JOIN weekly_usage u
       ON u.account = a.account
      AND u.week_start >= DATE '2026-06-01'
GROUP BY a.account
ORDER BY recent_actions;
```

> [!TRY]
>
> One year ago Nodara had 80 customers with an MRR of 160 million. Today 68 of them still pay. Those who left used to pay 14 million, some customers moved to lower plans and pay 6 million less, others bought more for 28 million. In addition 25 new customers bring 50 million. Calculate logo retention, GRR and NRR.

> [!ANSWER]
>
> Logo retention is 68 / 80 = 85%.
>
> GRR is (160 − 14 − 6) / 160 = 87.5%. NRR is (160 − 14 − 6 + 28) / 160 = 105%.
>
> The 50 million from new customers belongs to none of these. If you add it, you get 218 / 160 = 136%, a nice number that answers a different question.

## In short

Measure both the customers and the money you lose, and show NRR next to GRR. Compare cohorts at the same age and leave future months empty. To find the moment when customers leave, use only customers you have observed for long enough. The earliest sign is often silence, so make sure your query does not miss the silent ones.
