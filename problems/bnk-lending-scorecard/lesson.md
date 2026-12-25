# Lending decisions and scorecards

If a bank approves every application, bad debt will sink it. If it rejects every one, there is nothing left to do. The job of a lending analyst is to find a sensible point in between, and to explain why that point was chosen.

You will learn to read the loan application funnel, check whether a credit score ranks risk correctly, calculate the expected loss that goes into the interest rate, and test whether lending decisions are fair.

## The application funnel

An application goes through several steps: submitted, documents complete, approved, signed and disbursed. The two most watched rates are the **approval rate** (approved over decided) and the **take-up rate** (disbursed over approved).

Suppose there are 1,000 applications, 800 have a decision, 480 are approved and 360 are disbursed. The approval rate is 480 / 800 = 60%. You do not divide by 1,000, because the other 200 are waiting, not rejected. The take-up rate is 360 / 480 = 75%, meaning one in four approved customers goes elsewhere. That is a reason to review the interest rate and the response time.

When the approval rate rises, customers may have improved, or the bank may have relaxed its criteria. To find out, split the rate by score band.

## Can the credit score be trusted?

A credit score ranks customers by risk. The first check is simple: the higher the band, the lower the **bad rate** must be.

| Band | Bad rate | |
|---|---|---|
| 700+ | 1.0% | good |
| 650-699 | 2.1% | good |
| 600-649 | 6.8% | |
| 550-599 | 6.5% | the order is broken |

In this table the 550-599 band has a lower bad rate than 600-649, so the order is reversed and needs a closer look.

For an honest bad rate, define "bad" precisely, for example 90 days or more past due within 12 months, and only include loans that are at least 12 months old. Suppose a band has 1,000 loans: 600 are 12 months old and 30 of them went bad. The other 400 are recent, with 2 bad ones. Over all loans the bad rate is 3.2%, but over the mature ones it is 5.0%. The first figure makes the band look much safer than it is.

One thing you can never know for certain is how rejected applicants would have repaid. Estimating this is called **reject inference**. Because it is only an estimate, a bank that wants to lower the minimum score should try it on a small group first.

## Expected loss

![PD × LGD × EAD](/lessons/bnk-lending-scorecard/el-parts.svg)

```formula
EL = PD × LGD × EAD
```

**PD** is the probability that the customer stops paying. **EAD** is the amount owed at that moment, often higher than today because people in trouble tend to use up their credit limit. **LGD** is the share that is lost after the collateral has been sold.

For LGD you have to reduce the value of the collateral, because a forced sale always brings in less. Say a customer owes 200 million and pledged a car worth 150 million. A quick sale loses 30% of the value, so the bank recovers 105 million. The loss is 95 million and LGD is 95 / 200 = 47.5%. If the collateral were a house worth 400 million, the recovery would exceed the debt, and LGD would be 0, not negative.

Expected loss is a normal cost of lending, and it has to be included in the interest rate.

## Checking fairness

A lending model must not use sensitive attributes such as gender or religion. Also watch for variables that quietly stand in for them; a postcode, for instance, can represent a whole community.

A common test compares approval rates between groups. If group X is approved at 60% and group Y at 42%, the ratio is 42 / 60 = 0.70. Many teams investigate when it falls below 0.80. The next step is to compare the two groups within the same score band. If customers with the same score still have different approval rates, something other than risk is influencing the decision.

The bank should also record the reason for every rejection, and let a person review the cases where a customer complains.

> [!TRY]
>
> A loan has a PD of 2%, an LGD of 40% and an EAD of 50 million VND. Calculate the expected loss as an amount and as a percentage. With a funding cost of 4% and a servicing cost of 2.5%, what is the lowest interest rate that covers everything?

> [!ANSWER]
>
> Expected loss = 2% × 40% × 50,000,000 = 400,000 VND, or 0.8% of the loan.
>
> The lowest rate is 4 + 2.5 + 0.8 = 7.3%, before any profit.

## In short

A good scorecard ranks risk in the right order. For the bad rate, use only loans that are old enough, with a definition agreed in writing. Expected losses go into the interest rate, while losses beyond that need reserve capital.
