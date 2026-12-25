# Customer retention and CRM

Mira Beauty welcomes 5,000 new customers in March, and the team is proud. In April, 4,100 of them do not come back. The shop is pouring water into a leaking bucket, and every new customer costs advertising money.

This lesson helps you divide customers into groups that need different care, read a cohort table to see whether people return, define when a customer has left, and calculate what a customer is worth.

## Group customers with RFM

**RFM** groups customers by three very simple questions:

| Letter | Question | Good value |
|---|---|---|
| Recency | How many days since the last order? | small |
| Frequency | How many orders in the period? | large |
| Monetary | How much money in the period? | large |

Each value is turned into a score from 1 to 5, with 5 as the best. Recency has to be reversed, because the more recently someone bought, the higher the score.

Look at these three customers:

| Customer | Last order | Orders | Spent | Reading | Action |
|---|---|---|---|---|---|
| An | 6 days ago | 9 | 4.5 m | Champion | Early access, no discount |
| Binh | 95 days ago | 8 | 4.1 m | At risk | Personal message now |
| Chi | 4 days ago | 1 | 0.3 m | New | Help with the second order |

An and Binh have spent almost the same amount. If you only look at total spending, you treat them alike and may lose Binh, who has not been back for three months.

Calculate recency against a fixed reference date, such as the last day of the month. If you use today's date, the same report gives a different result tomorrow.

## Do customers come back?

A **cohort** is a group of customers whose first purchase was in the same month. **Retention** in month n is the share of that group who bought something in that month.

![Retention curves of three cohorts](/lessons/mkt-retention-crm/retention.svg)

| Cohort | Size | M1 | M2 | M3 |
|---|---|---|---|---|
| January | 1,000 | 30% | 22% | 19% |
| February | 1,200 | 31% | 23% | |
| March | 5,000 | 18% | | |

Reading across a row, you see how one group changes over time. The rate usually falls quickly at first and then levels off, and that level part is your loyal customers. Reading down a column, you compare groups at the same age. In column M1, March reaches only 18% while the two earlier months are at 30% or more, so something is different about this group.

It turns out that March was the month of a 70% voucher. The number of customers grew fourfold, but fewer of them stayed. Even so, 5,000 × 18% = 900 people returned, more than the 372 from February. To know whether the campaign was worth it, you also need the cost per customer and what these 900 buy without a voucher.

Leave cells empty when not enough time has passed. Writing 0% there drags the averages down and worries readers for no reason.

## When has a customer left?

A subscription service knows the exact day a customer cancels. A shop does not, so it needs its own rule, for example that a customer without an order in the last 90 days has left (**churn**).

Where does 90 come from? Look at the time between two purchases. If 90% of repeat purchases happen within 75 days, a customer who has been silent for 90 days will probably not return. For cosmetics 90 days is reasonable. For mattresses you need a much longer period.

```sql
SELECT customer_id,
       DATE '2026-06-30' - MAX(order_date) AS recency_days,
       COUNT(*)                            AS frequency,
       SUM(amount)                         AS monetary,
       MAX(order_date) < DATE '2026-06-30' - 90 AS churned
FROM orders
WHERE status = 'completed' AND order_date <= DATE '2026-06-30'
GROUP BY customer_id;
```

## What is a customer worth?

**LTV** (lifetime value) is the total profit a customer brings over the whole time they buy from you.

```formula
LTV = contribution per order × orders per year × years as a customer
Years as a customer ≈ 1 ÷ yearly churn rate
```

Suppose the average order is 400,000 VND with a 30% margin, so each order earns 120,000 VND. Customers buy three times a year and 40% leave each year, so an average customer stays 1 / 0.4 = 2.5 years. LTV is 120,000 × 3 × 2.5 = 900,000 VND.

If a new customer costs the shop 250,000 VND, the ratio of LTV to CAC is 3.6. Many companies aim for 3 or more, so this is quite good. Still, the first order only earns 120,000 VND, and it takes until the third order, about eight months later, to recover the cost. A young shop can be profitable on paper and still run out of cash.

> [!WARNING] Base LTV on profit, not on revenue
>
> With revenue, the LTV in this example would be 3 million VND and every campaign would look cheap. This is the most common mistake with LTV.

> [!TRY]
>
> Channel P has a CAC of 100,000 VND, a profit of 60,000 per order, 2 orders a year and 80% yearly churn. Channel Q has a CAC of 300,000 VND, a profit of 100,000 per order, 4 orders a year and 40% yearly churn. Which channel would you give more budget?

> [!ANSWER]
>
> The LTV of P is 60,000 × 2 × 1.25 = 150,000 VND, 1.5 times its CAC. The LTV of Q is 100,000 × 4 × 2.5 = 1,000,000 VND, 3.3 times its CAC.
>
> Q is the better investment even though each customer costs three times as much. Before you raise the budget sharply, check whether Q can still grow, because the next customers usually cost more.

## In short

RFM tells you what to say to each group of customers, and a cohort table tells you whether they come back. In retail, churn is a rule you set yourself and must be able to explain. Base LTV on profit, then compare it with CAC and the time needed to recover the cost.
