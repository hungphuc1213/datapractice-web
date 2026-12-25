# Marketing channels and the funnel

Mira Beauty's new ad video reaches two million views, and the whole marketing team celebrates. On Friday the shop counts the orders that came from it: thirty-one. There are many steps between a view and an order, and each of them can be measured.

In this lesson you learn to read a marketing funnel and find the step with a problem, get to know the six most common advertising metrics, and check whether a campaign really makes money.

## The marketing funnel

At every step some customers leave. That is normal. Your job is to find the step that loses more than usual.

![Marketing funnel with the weak step](/lessons/mkt-channels-funnel/funnel.svg)

| Step | Count | Rate from the step before |
|---|---|---|
| Impressions (ad shown) | 500,000 | |
| Clicks | 5,000 | 1.0% |
| Product page | 4,000 | 80% |
| Added to cart | 800 | 20% |
| Order | 100 | 12.5% |

Suppose 25% of carts became orders last month and only 12.5% this month, while the ads and the product page have not changed. The problem is then at the checkout. Perhaps the delivery fee appears too late, the payment fails, or customers are forced to register. Buying more ads now only sends more people to the broken part.

When you build a funnel, count the same thing at every step. Clicks count actions, visitors count people, and one person can click three times. Choose people or sessions for the whole funnel; otherwise some rates may even exceed 100%.

## Six advertising metrics

| Metric | Formula | Question |
|---|---|---|
| CTR | clicks / impressions | Is the ad attractive? |
| CPM | spend / impressions × 1,000 | Is this audience expensive? |
| CPC | spend / clicks | What does a visit cost? |
| CVR | orders / clicks | Does the page convince? |
| CPA | spend / orders | What does an order cost? |
| ROAS | revenue / spend | How much revenue per dong spent? |

Try them on a campaign that spends 10 million VND and gets 500,000 impressions, 5,000 clicks, 100 orders and 40 million in revenue. CTR is 5,000 / 500,000 = 1%. CPM is 20,000 VND, the price of a thousand impressions. CPC is 10 million / 5,000 = 2,000 VND. CVR is 100 / 5,000 = 2%. CPA is 10 million / 100 = 100,000 VND, and ROAS is 40 / 10 = 4.0.

These metrics are connected, so you can check yourself. CPA always equals CPC divided by CVR, here 2,000 / 2% = 100,000 VND. If it does not match, one of the numbers was taken from a different scope.

## A high ROAS does not guarantee a profit

A ROAS of 4 means that each dong of advertising brings in four dong of revenue. To know whether that is profitable, you also need the product's margin.

```formula
Break-even ROAS = 1 ÷ margin rate (before advertising)
Profit after ads = revenue × margin rate − spend
```

Take two campaigns that both spend 10 million and bring in 40 million. The serum campaign has a 30% margin, so it earns 40 × 30% − 10 = 2 million. The hair dryer campaign has a 20% margin, so it loses 2 million: 40 × 20% − 10 = −2. Serum breaks even at a ROAS of 3.33, while hair dryers need 5.0. If the whole shop uses a single ROAS target, products that lose money keep getting budget.

## Rates across several campaigns

When you combine campaigns, add up each component first and divide afterwards. If you average the rates, a tiny campaign has as much influence as the largest one.

```sql
SELECT channel,
       SUM(clicks) * 100.0 / NULLIF(SUM(impressions), 0) AS ctr_pct,
       SUM(spend) / NULLIF(SUM(orders), 0)              AS cpa,
       SUM(revenue) / NULLIF(SUM(spend), 0)             AS roas
FROM ad_daily
GROUP BY channel;
```

`NULLIF` handles days without clicks or orders. A campaign with no orders does not have a CPA yet, so an empty value is more accurate than 0.

It is also easy to confuse CPA with **CAC**. CPA is based on orders, CAC on new customers. If half of the orders come from existing customers, CAC is twice the CPA. And because a click today may become an order next week, do not judge a campaign that only ran yesterday.

> [!TRY]
>
> The shop is running these two campaigns. If you had to stop one, which would it be?
>
> | Campaign | Spend | Orders | Revenue | Margin |
> |---|---|---|---|---|
> | Lipstick | 20 m | 250 | 50 m | 50% |
> | Perfume | 20 m | 50 | 60 m | 30% |

> [!ANSWER]
>
> Lipstick has a ROAS of 2.5 and earns 50 × 50% − 20 = 5 million. Perfume has a ROAS of 3.0 but loses 2 million: 60 × 30% − 20 = −2. The campaign with the higher ROAS is the one losing money, so perfume is the candidate to stop.
>
> Before stopping it, check whether perfume customers come back to buy more. If they do, the initial loss may be recovered.

## In short

Find the weakest step in the funnel before you buy more advertising. Compare ROAS with each product's break-even point to know whether a campaign is profitable. When you combine figures, add first and divide afterwards.
