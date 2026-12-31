# Capstone: Report to the Board

On Friday the board of UrbanCart meets to look back at the first half of 2026. They have 20 minutes, and the real question is not "how much did we sell" but "what should we do differently in the next six months".

You already have the tools: several fact tables, context transition, fair comparisons over time, customer analysis. This lesson puts them together on one page. The four exercises are the four parts of that page.

## 1. Start with the questions, not with Power BI

Before you drag the first visual, write down what the board will ask, in the order they will ask it:

| Question | What to calculate | Exercise |
|---|---|---|
| Did we reach the target? | revenue, target, growth | Part 1 |
| Why did it turn out this way? | customers lost, gained and kept | Part 2 |
| Should we buy more goods? | stock, months until it is sold | Part 3 |
| So what do we do? | the gap, how to close it, a recommendation | Part 4 |

Each question becomes one block on the page, from top to bottom. Someone who reads for ten seconds must still take away the first line.

![The page layout: each block answers one question](/lessons/pbii-capstone/board-page.svg)

A number that answers none of these questions goes to a detail page, or away.

## 2. Reached or missed: a small gap changes the conclusion

Six months of revenue come to 619.3 million, against a target of 614 million. That is 100.9%, so the target was reached?

Not so fast. The 619.3 million include 6.1 million from the region Unknown, customers whose region was never recorded. Nobody set a target for them. Count only the three regions that have one:

| | Revenue | Target | Achievement |
|---|---|---|---|
| Central | 140.2 million | 154 million | 91.0% |
| North | 211.3 million | 201 million | 105.1% |
| South | 261.7 million | 259 million | 101.0% |
| **Three regions** | **613.2 million** | **614 million** | **99.9%** |

The rule: **both sides of a ratio must describe the same group**. Whenever you calculate a ratio in a Total row, ask whether some row contributes to one side only.

The solution is to visit the regions one by one and add only those with a target:

```dax
Revenue with Target =
SUMX (
    VALUES ( dim_customer[region] ),
    IF ( NOT ISBLANK ( [Target to Date] ), [Revenue] )
)
```

Do not hide the 6.1 million. Keep Unknown in the table with an empty achievement and add a one-line note. If a reader adds up 619.3 million and the report does not explain the difference, they will doubt the other numbers too.

## 3. Why it fell: split the change

Compared with the same period of 2025, revenue fell by 75.9 million, or 10.9%. There are two very different explanations: customers buy less, or there are fewer customers. Each leads to a different action, so split the change:

- **Lost**: customers who bought in the earlier period but not in this one.
- **Gained**: customers who bought in this period but not in the earlier one.
- **Kept**: customers who bought in both, and whether they spent more or less.

![From 695.2 million down to 619.3 million](/lessons/pbii-capstone/bridge.svg)

Customers who stayed spent 10.9 million more. So "customers buy less" is wrong. The problem is that 177 customers stopped buying and took 408 million with them, while the 133 who came in replaced only 321.2 million.

In DAX, pay attention to the customer table you iterate. `VALUES ( fact_orders[customer_id] )` holds only customers with an order in the filtered period, so most of those who left are not in it. Start from `dim_customer`.

> [!WARNING] "Lost" does not always mean gone
>
> Here, Lost only means no purchase in the first half of 2026. Some of these customers will be back for the year-end season. "Gained" also includes customers from 2024 who returned. Write the definition right below the chart.

## 4. Should we buy more goods?

Knowing that 5,606 units are in stock does not settle anything. The right question is: at the current pace of sales, **how long** will they last?

> Months of cover = closing stock ÷ average units sold per month

The top is a balance, so take only the last count. The bottom is a flow, so add it up over time. Use the full last 12 months, because November sells almost 1.8 times as many units as July.

![Months of cover per category](/lessons/pbii-capstone/cover.svg)

Even Fashion, the lowest, lasts almost 16 months, and Electronics more than 40. The money is sitting in the warehouse. The answer to Purchasing is: not now.

## 5. From a number to a recommendation

"Central reached 91%" is an observation. The board needs the next sentence. A useful recommendation has four parts:

| Part | Example |
|---|---|
| Conclusion | Central is the only region below its target, 13.8 million short. |
| Evidence | The customers it lost spent 93.6 million in the same period last year. |
| Action | Call former customers and look for new ones too, because closing the gap would take 14.8% of the lost revenue. |
| Assumption | Winning back up to 10% is realistic. |

The last part is the one most often forgotten. The 10% does not come out of the data, it is a judgement. Once it is written down, readers can challenge that one point instead of doubting the whole report.

One more word on the Total row. North is 10.3 million ahead, South 2.7 million ahead, Central 13.8 million behind. Netted out, the company is only 0.8 million short, which sounds like nothing to worry about. But the question here is "which region needs help", so the Total has to **add up the gaps**:

```dax
Gap to Target =
SUMX (
    VALUES ( dim_customer[region] ),
    IF (
        NOT ISBLANK ( [Target to Date] ),
        MAX ( [Target to Date] - [Revenue], 0 )
    )
)
```

## 6. Check before you send

Spend 15 minutes on this list. It costs far less than a wrong number in the middle of the meeting.

1. **Reconcile the total.** Does the revenue on the page match the figure from Accounting? If not, can you explain the difference?
2. **Add up the parts.** Does Lost + Gained + Kept equal Change, for every region and in the Total?
3. **Compare the same period.** Does every "against last year" stop on 30 June 2025?
4. **Look for empty cells.** What does a region without a target show: blank, 0%, or a red flag?
5. **Try the slicers.** Choose one region, two regions, then none. Is the title still right?
6. **Ask someone else to read it.** Show the page to a colleague for 30 seconds and ask what they take away. If it is not what you meant, change the page.

When you present, give the recommendation first and the numbers second. If the meeting is cut short, the board has already heard the most important part.

> [!TRY]
>
> A colleague writes this recommendation: "Revenue is down 10.9%. We suggest a 10% discount for all customers to boost demand." Based on the numbers in this lesson, what is your feedback?

> [!ANSWER]
>
> The proposal does not fit the cause. Customers who stayed are not buying less, they spent 10.9 million more. A discount for everybody cuts the revenue from the group that buys regularly, while those who left may never hear of it.
>
> A better fit: contact the 177 customers who stopped buying, starting with Central because it is the only region below its target. Test it on a small group, measure how many return, then expand. Also say clearly that the data shows **who** left, but not **why**.

## In short

Go from the questions to the page, not the other way round. Both sides of a ratio must cover the same scope. Split a change before you explain it. And finish with something to do, with the assumption written next to it.

Once the four exercises are done, you have completed Intermediate Power BI.
