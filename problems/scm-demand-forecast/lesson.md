# Demand forecasting

Every forecast is wrong, so the useful questions are how wrong and in which direction. A forecast that misses by 15%, sometimes high and sometimes low, is easier to work with than one that is too high every single month.

This lesson introduces a few simple forecasting methods, two metrics for scoring a forecast, and what to do with the sales history before you use it.

## Start with the simplest method

| Method | Forecast | Good for |
|---|---|---|
| Naive | last period | a reference for every other method |
| Seasonal naive | same period last year | strong seasons, Tet |
| Moving average | mean of the last n periods | stable demand with noise |

A moving average smooths out random swings, but it reacts slowly. Suppose the last three months sold 110, 120 and 130, and next month will turn out to be 140. The naive forecast says 130 and is 10 short. The three-month average says 120 and is 20 short. When demand rises steadily, a moving average always lags behind. When demand is flat and noisy, it beats the naive forecast.

Whichever method you choose, only use what was known on the day of the forecast. If the April forecast contains April sales, the test looks beautiful and never repeats in real life.

## Measure errors with WAPE and bias

![Bias against random error](/lessons/scm-demand-forecast/bias-wape.svg)

```formula
WAPE = sum of |forecast − actual| / sum of actual
bias = sum of (forecast − actual) / sum of actual
```

**WAPE** tells you how large the error is. **Bias** tells you which way the forecast leans: a positive number means it is above actual sales and stock will be left over. You need both, because errors in opposite directions cancel out in bias but still count fully in WAPE.

Look at two planners, with actual sales of 100 a month over four months:

| Planner | Forecasts | WAPE | Bias |
|---|---|---|---|
| Lan | 120, 80, 110, 90 | 60 / 400 = 15% | 0% |
| Minh | 110, 110, 110, 110 | 40 / 400 = 10% | +10% |

Minh has the lower WAPE, but forecasts 10 too many every month, so after four months the warehouse holds 40 extra units. Lan misses by more each month, yet the total is right. Fortunately a constant error like Minh's is easy to fix: just lower the forecast a little.

You may also meet MAPE, the average of each period's percentage error. It is easily distorted when sales are small. A month that sells 2 against a forecast of 6 counts as 200% wrong, and a month with zero sales cannot be calculated at all.

## Compare with the naive forecast

A tool with a WAPE of 18% sounds fine until you learn that the naive forecast is only 16% wrong. So put the two numbers side by side in your report, for example: "WAPE 14%, naive 19%, the forecast removes about a quarter of the error." The reader sees at once whether the tool is worth its price.

## Clean the sales history

Before forecasting, deal with the places where sales do not reflect real demand.

The most important are out-of-stock days. Suppose a product sells 200 units in June but was unavailable for 10 days. If you keep the 200, you forecast 200, order 200 and run out again. Real demand is 200 / 20 × 30 = 300.

Mark promotion weeks as well, or the peak will come back in next year's forecast. And months without sales often have no row in the table, so build the full calendar and fill in 0:

```python
d = forecasts.merge(actuals, on=["sku", "month"], how="left")
d["units"] = d["units"].fillna(0)
```

Finally, forecast at the level where the decision is made. Total company demand is much easier to predict than one product in one store, but the person ordering for the store needs the detailed number.

> [!TRY]
>
> The forecast for three months is 50, 60, 70. Actual sales are 40, 60, 80. Calculate WAPE and bias.

> [!ANSWER]
>
> The absolute errors add up to 10 + 0 + 10 = 20 and actual sales to 180, so WAPE = 20 / 180 = 11.1%. Bias = (10 + 0 − 10) / 180 = 0%.
>
> Bias is zero, but there is still something to notice: the forecast was too high in the first month and too low in the last. Demand is growing faster than you expected.

## In short

WAPE measures the size of the error and bias its direction, and you should report both. A forecast is only worth using if it beats the naive one. Before forecasting, correct the months with stock-outs and add the months with zero sales.
