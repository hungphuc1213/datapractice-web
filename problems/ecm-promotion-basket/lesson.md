# Promotions and baskets

"The weekend promotion sold 900 packs instead of 500, a huge success!" Then someone recalculates the profit: 16 million instead of the usual 20 million. The whole team worked harder to earn less.

This lesson shows you how to judge a promotion properly, work out the break-even quantity before it starts, and find products that are often bought together.

## How much would you have sold anyway?

To know whether a promotion worked, you need something to compare it with. That reference is called the **baseline**: the expected sales without the promotion. A simple way is to average the same weekday over the previous weeks. A better way is to compare with a group of customers who did not see the offer.

![Sales against the baseline](/lessons/ecm-promotion-basket/baseline.svg)

Suppose the last four Saturdays sold 480, 510, 520 and 490 packs, so the baseline is 500. The promotion Saturday sells 900, apparently 400 more. But the following Saturday sells only 420, 80 below normal, because many customers had stocked up early. The real effect of the promotion is 400 − 80 = 320 packs.

Customers buying early is called **pull-forward**, so your evaluation has to include the weeks after the promotion. Another common effect is **cannibalisation**: the discounted product takes sales away from the one next to it.

## Did the promotion make money?

```formula
profit with promotion    = promo units × (promo price − cost) − fixed cost
profit without promotion = baseline units × (normal price − cost)
incremental profit       = the difference
```

The easiest part to forget is the customers who would have bought anyway. They were willing to pay the normal price, and the promotion gave them a discount too.

Take a product priced at 100 with a cost of 60 and a 20% discount. Profit per pack falls from 40 to 20, so you have to sell twice as many just to earn the same. Calculate this break-even quantity before every promotion:

```formula
Volume needed = baseline units × normal margin per unit ÷ promotion margin per unit
```

The thinner the margin, the riskier the discount. For a product with a 20% margin, a 10% discount already removes half of the profit.

## Which products are bought together?

Basket analysis uses three metrics:

| Measure | Question | Formula |
|---|---|---|
| Support | How frequent is the pair? | orders with A and B / all orders |
| Confidence | When A is bought, how often is B? | orders with A and B / orders with A |
| Lift | Is it more than chance? | confidence / share of orders with B |

Try it with bread and jam in 1,000 orders. Bread is in 200 orders, jam in 80, and 40 orders contain both. Support is 40 / 1,000 = 4%. Confidence from bread to jam is 40 / 200 = 20%. Normally only 8% of orders contain jam, so lift is 20% / 8% = 2.5. Customers who buy bread are 2.5 times as likely to buy jam as the average customer, and placing the two side by side makes sense.

Why not stop at confidence? Look at milk, which is in 60% of all baskets. If 60% of bread buyers also buy milk, lift is only 1. They buy milk because everybody does, and bread has nothing to do with it. A lift above 1 means two products tend to go together; below 1 means they replace each other.

With few orders, lift jumps around a lot. Set a minimum number of orders first, then read the results.

## How do you use the result?

Two products with a high lift and good margins can become a bundle. If one of them is something everyone buys anyway, there is no need to discount it. Two products with a lift below 1 should not be promoted in the same week, because they compete for the same customers.

Lift only says that two products often appear together, not that one makes people buy the other. Test the bundle on part of your customers before rolling it out.

> [!TRY]
>
> A product costs 50 with a unit cost of 30, and is discounted by 10%. The baseline is 300 units and the promotion sells 380. Compare the profit in both cases, then find the break-even quantity.

> [!ANSWER]
>
> Without the promotion the shop earns 300 × 20 = 6,000. With it, the price is 45, so the shop earns 380 × 15 = 5,700. Units rose by 27% but profit fell by 300.
>
> To break even, the shop has to sell 300 × 20 / 15 = 400 units.

## In short

To judge a promotion you need a baseline, a look at the weeks that follow, and the discount given to customers who were going to buy anyway. When you read lift, check the number of orders behind it to see whether it can be trusted.
