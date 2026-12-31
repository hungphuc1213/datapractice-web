# Advanced Time Intelligence

In July 2026 the director of UrbanCart opens the report and sees revenue down 59.5% on last year. An emergency meeting is called that morning. Around noon someone notices: 2026 has only six months so far, and the 2025 column has all twelve.

The time functions were not wrong. They compared exactly what they were asked to compare. This lesson is about questions on time that go beyond "this month against last month".

## 1. A year does not always start in January

Many companies close their books on 31 March, 30 June or 30 September. `DATESYTD` has a second argument for this: the **last day** of the fiscal year, written month-day.

```dax
Revenue FYTD =
CALCULATE ( [Revenue], DATESYTD ( dim_date[date], "06-30" ) )
```

| Month | Revenue | Calendar year to date | Fiscal year to date |
|---|---|---|---|
| May 2025 | 143,210,450 | 575,857,900 | 1,340,931,100 |
| Jun 2025 | 119,375,050 | 695,232,950 | 1,460,306,150 |
| Jul 2025 | 98,527,450 | 793,760,400 | 98,527,450 |

In July the last column starts again. Add a fiscal year column to the Date table too, so that readers can filter and group by the company's own year.

## 2. Sliding windows: three months, twelve months

November 2025 brought in 210.3 million, almost twice as much as October. Month by month, the trend is hard to see. A three-month average takes the current month and the two before it, and slides along with every row.

![A three-month window sliding over the turn of the year](/lessons/pbii-time-intelligence/window.svg)

`DATESBETWEEN` creates this range from a first to a last day. `EDATE` with a negative number goes back in time: two months before 1 February 2026 is 1 December 2025.

```dax
Revenue 3M =
CALCULATE (
    [Revenue],
    DATESBETWEEN (
        dim_date[date],
        EDATE ( MIN ( dim_date[date] ), -2 ),
        MAX ( dim_date[date] )
    )
)
```

This returns the **sum** of three months. For the average, calculate each month first and average them with `AVERAGEX ( VALUES ( dim_date[month_start] ), [Revenue] )` over the same range. Do not simply divide by 3: the first month in the data has no two months before it.

> [!WARNING] DATESINPERIOD and the last day of the month
>
> You will meet many formulas with `DATESINPERIOD ( dim_date[date], MAX ( dim_date[date] ), -3, MONTH )`. This function counts back from the **last** day. Three months before 28 February is 28 November, so the range starts on 29 November and picks up two extra days. The average of February 2026 then becomes 90.4 million instead of 118.2 million, because it is divided by four months. April, June and November are off as well. All other months are right, which makes the mistake hard to spot.

A twelve-month window has another advantage. It always contains one Tết season and one year-end sale, so any two of its values can be compared.

> [!WARNING] Months that have not happened yet
>
> UrbanCart's Date table runs to 31 December 2026, but the orders stop in June. The window of July still contains May and June, so it returns a number, and the chart draws a line that is not real. Wrap the calculation in `IF ( NOT ISBLANK ( [Revenue] ), … )`.

## 3. A running total over several years

`TOTALYTD` starts from zero every new year. If you need one line that climbs from the first day of business until today, write the condition yourself:

```dax
Revenue to Date =
VAR LastDay = MAX ( dim_date[date] )
RETURN
    CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] <= LastDay )
```

`LastDay` has to be stored **first**. It keeps the last day of the current row, while `ALL` removes the filter of that row so that earlier years become visible.

## 4. A fair comparison

Back to the emergency meeting. To compare fairly, cut 2025 at the day on which the 2026 data stops, and only then calculate growth.

![Two ways to compare 2026 with 2025](/lessons/pbii-time-intelligence/fair.svg)

Revenue is indeed down, but by 10.9% and not by 59.5%. And the fair comparison shows what is worth discussing:

| Channel | Against all of 2025 | Against Jan–Jun 2025 |
|---|---|---|
| App | −51.1% | +3.2% |
| Marketplace | −55.8% | +5.2% |
| Website | −70.0% | −34.2% |
| Social | −68.6% | −36.2% |

App and Marketplace are still growing. Website and Social are the ones to look at. In the middle column all four channels "collapse", so nobody would notice the difference.

The formula has two steps: find the day of the last order, then shift only the days up to that point back by one year.

```dax
Revenue LY to Date =
VAR LastOrder =
    CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        [Revenue],
        SAMEPERIODLASTYEAR (
            FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )
        )
    )
```

**Daily** figures have one more trap. 7 June 2026 is a Sunday, and 7 June 2025 was a Saturday. Retailers therefore go back 364 days, exactly 52 weeks, with `DATEADD ( dim_date[date], -364, DAY )`, and compare Sunday with Sunday. Tết falls on a different date every year, so it needs a mapping table that you make yourself.

## 5. Stock: a number that does not add up over time

Three months of revenue add up to the revenue of the quarter. Stock does not, because the same goods are counted again every month.

![Stock in the first quarter of 2026](/lessons/pbii-time-intelligence/stock.svg)

Figures like this are called **semi-additive**: you can add them across categories or warehouses, but not across time. Account balances and headcount behave the same way. For these, take the value at the end of the period:

```dax
Closing Stock =
CALCULATE (
    SUM ( fact_stock[stock_units] ),
    LASTNONBLANK ( dim_date[date], CALCULATE ( SUM ( fact_stock[stock_units] ) ) )
)
```

`LASTNONBLANK` finds the last day that **has a count**. `LASTDATE` simply takes the last calendar day. In January 2026 the stock was counted on Friday the 30th, so `LASTDATE` returns the 31st and the cell is empty.

> [!TRY]
>
> In a monthly table for 2026, the measure `Revenue YoY %` shows −100% for every month from July to December. Why, and how do you fix it?
>
> ```dax
> Revenue YoY % =
> VAR LastYear =
>     CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )
> RETURN
>     DIVIDE ( [Revenue] - LastYear, LastYear )
> ```

> [!ANSWER]
>
> July 2026 has no orders yet, so `[Revenue]` is blank. In a subtraction, blank counts as 0, and the result is (0 − LastYear) / LastYear = −100%.
>
> Check the current period first:
>
> ```dax
> Revenue YoY % =
> VAR Now = [Revenue]
> VAR LastYear =
>     CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )
> RETURN
>     IF ( NOT ISBLANK ( Now ), DIVIDE ( Now - LastYear, LastYear ) )
> ```
>
> This repairs the monthly rows. The Total row still compares half a year with a full one, so it needs `Revenue LY to Date` from section 4.

## In short

Before writing a time formula, answer three questions: when does the year start, on which day does the data stop, and can this number be added over time? Most wrong reports about time skip one of the three. The DAX itself is rarely the problem.
