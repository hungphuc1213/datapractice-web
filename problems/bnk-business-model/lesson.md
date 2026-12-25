# How banks make money

A shop buys goods and resells them at a higher price. A bank does something similar, except that its product is money. It takes deposits at 3.4% and lends at 9.1%.

This lesson explains a bank's two sources of income, how to calculate its margin, why every bank wants your salary account, and a mistake with balances that new analysts make very often.

## Two sources of income

The larger one is **net interest income** (NII): interest received minus interest paid. The second is fees from cards, transfers and insurance. Fees do not tie up capital, so banks like them very much.

![Interest margin and fee income](/lessons/bnk-business-model/bank-model.svg)

From these two sources the bank pays its running costs and covers the loans it cannot recover. Take a loan of 100 million VND for one year: it brings in 9.1 million of interest, depositors receive 3.4 million, and 5.7 million remain. After 1.0 million of expected credit losses and 2.2 million of operating costs, the bank has 2.5 million before tax.

## NIM, the bank's margin

```formula
NIM = annualised net interest income / average earning assets
```

Earning assets are loans, bonds and deposits at other banks. Buildings and cash in the vault earn nothing, so they are left out.

For example, net interest income in one quarter is 450 billion. Earning assets are 48,000 billion at the start and 52,000 billion at the end, 50,000 on average. The quarterly margin is 450 / 50,000 = 0.9%, and multiplied by 4 it gives 3.6% a year.

Why the average? The income was earned over the whole quarter, while the closing figure only describes the last day. Divided by 52,000 you would get 3.46% and believe the margin is falling, when the bank is only growing.

## CASA, the cheap funding

**CASA** is the money in current accounts and savings accounts without a term. Customers can withdraw it at any time, so it earns almost no interest. Term deposits cost the bank far more.

```formula
CASA ratio = CASA balance / total deposits
```

Suppose CASA costs 0.2% and term deposits 5.0%. With CASA at 30%, the average cost of funds is 0.3 × 0.2 + 0.7 × 5.0 = 3.56%. With CASA at 40%, it is 0.4 × 0.2 + 0.6 × 5.0 = 3.08%. On 50,000 billion of deposits, those 0.48 points are worth 240 billion a year. This is why banks compete for salary accounts and offer free transfers.

## Do not add balances over time

| Type | Example | Over time |
|---|---|---|
| Stock | balance, outstanding, number of customers | take the last value or an average |
| Flow | transactions, interest, disbursements | add |

A balance is like a photo taken at one moment. If you add the balances of every day in a month, you get a number about thirty times too large. When in doubt, think of your own account: adding your transfers in January and February makes sense, adding the balances of the two months does not.

For month-end figures, choose one common date for all accounts:

```sql
SELECT MAX(balance_date) AS month_end
FROM daily_balances
GROUP BY DATE_TRUNC('month', balance_date);
```

If you took the last date of each account instead, an account closed on the 3rd would still be counted on the 31st.

> [!TRY]
>
> What are total deposits on 31 May?
>
> | Account | Last record | Balance |
> |---|---|---|
> | A | 31 May | 50 |
> | B | 31 May | 20 |
> | C | 3 May (closed) | 10 |

> [!ANSWER]
>
> The total is 70. Account C no longer exists on 31 May, so it does not count.
>
> A query that takes the last record of each account returns 80 and includes money that left four weeks earlier. The right way is to find the last date of the month and read every account on that date.

## In short

Banks live on the interest spread and on fees. For NIM, use average earning assets and convert to a full year. Transactions can be added over time, while balances are read on one date or averaged.
