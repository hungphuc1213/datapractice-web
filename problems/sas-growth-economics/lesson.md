# Growth economics and pricing

A campaign costs 500 million VND and brings 100 paying customers. The director asks whether that is good. You cannot answer yet, because in a subscription business the money comes back month by month. What matters is how long it takes to recover the cost, and whether the customers stay that long.

This lesson goes from trial to payment, calculates what a customer costs and what a customer is worth, and then shows how to test a new price without fooling yourself.

## From trial to paid

Nodara offers a trial of 14 days. In June 400 trials start and 48 of them become paid, which is 12%. May had 20%, so marketing is worried.

But 190 of these 400 trials have not finished yet. Only 6 people in that group have paid so far, and the others are still trying the product. Among the 210 trials with a full 14 days, the rate is 42 / 210 = 20%, exactly as in May.

```formula
Trial-to-paid = trials that became paid ÷ trials that have finished
```

You will meet this principle in many other metrics: only judge cases that have had enough time.

## What does a customer cost?

**CAC** (customer acquisition cost) is the cost of winning one new paying customer.

```formula
CAC = all sales and marketing cost ÷ new paying customers
```

The word "all" matters. The campaign above cost 500 million in advertising, but salaries and tools of the sales team in the same period cost another 300 million. CAC is 800 / 100 = 8 million, not 5 million.

## How long until it pays back?

```formula
Monthly gross profit per customer = ARPA × gross margin
CAC payback = CAC ÷ monthly gross profit per customer
```

A customer pays 1 million per month on average. Hosting and support take 20%, so the gross margin is 80% and 800,000 VND is left each month. The payback is 8 / 0.8 = 10 months.

![A customer pays back after ten months](/lessons/sas-growth-economics/payback.svg)

If a customer leaves in month six, the company lost money on them although they paid 6 million. The longer the payback, the more cash a company needs in order to grow, even if every customer is profitable in the long run.

## What is a customer worth?

If 2.5% of the customers leave each month, a customer stays for about 1 / 0.025 = 40 months on average.

```formula
LTV = monthly gross profit per customer ÷ monthly churn
```

LTV is 0.8 / 0.025 = 32 million, four times the CAC. Many companies consider an LTV / CAC of 3 or more to be good. But with a churn of 5% instead of 2.5%, LTV falls to 16 million and the ratio to 2. Lowering churn usually has a far stronger effect than slightly cheaper ads.

> [!WARNING] LTV is an estimate
>
> The formula assumes that churn stays the same forever. A company that is two years old cannot know whether customers really stay for 40 months. When you present LTV, state the assumption and put the payback next to it, because the payback is based on numbers you have observed.

## Test a new price

Nodara shows the old price to half of its visitors and the new price to the other half.

| | Monthly price | Share who buy | Revenue per visitor |
|---|---|---|---|
| A, old price | 200,000 | 5.0% | 10,000 |
| B, new price | 260,000 | 4.2% | 10,920 |

Fewer people buy, but each visitor brings 9% more money. When prices differ, comparing the share of buyers is not enough, because a higher price nearly always means fewer buyers.

![The same difference with two levels of certainty](/lessons/sas-growth-economics/price.svg)

Could the difference of 920 VND be luck? With 10,000 visitors in each group, the 95% interval runs from about −410 to +2,250 VND. It contains 0, so there is no conclusion yet. With 40,000 visitors per group the interval narrows to about +250 to +1,590 VND, and the new price is better.

Even then the work is not finished. Follow the two groups for a few more months. If customers who pay the higher price leave faster, the early advantage melts away.

## Paid seats that nobody uses

A customer pays for 50 seats and only 20 people log in. For now this is comfortable revenue, but at the next renewal they will notice. Customers who use less than half of their seats may cut the contract, and customers above 90% are the ones to offer more. One query gives you both lists.

## Is the whole company healthy?

The **rule of 40** adds revenue growth and operating margin. A company that grows by 35% and loses 10% reaches 25 points, far from 40. The **runway** tells you how long the cash lasts: with 6 billion in the bank and a loss of 400 million per month, 15 months are left. Together the two numbers help to decide whether to speed up or to save.

> [!TRY]
>
> Webinars cost 120 million and bring 20 customers with an ARPA of 1.5 million and a monthly churn of 3%. Ads cost 300 million and bring 60 customers with an ARPA of 0.5 million and a churn of 6%. The gross margin is 80% for both. Which channel is better?

> [!ANSWER]
>
> Webinars: CAC 6 million, monthly gross profit 1.2 million, payback 5 months, LTV 1.2 / 0.03 = 40 million. LTV / CAC is 6.7.
>
> Ads: CAC 5 million, monthly gross profit 0.4 million, payback 12.5 months, LTV 0.4 / 0.06 = 6.7 million. The ratio is only 1.3.
>
> A customer from the ads is 1 million cheaper and much weaker. Before you move all the money to webinars, check whether the channel can still grow: 20 customers is a small group.

## In short

Calculate conversion only on finished trials. CAC includes all costs, payback uses gross profit rather than revenue, and LTV depends heavily on churn. In a price test, compare the revenue per visitor, look at the interval, and then keep watching whether the customers stay.
