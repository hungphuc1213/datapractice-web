# Expected verdict: WA
# Bug: takes the middle of the unsorted list
# Bug (vi): lấy phần tử giữa của list chưa sắp xếp
def median_price(prices):
    n = len(prices)
    if n % 2 == 1:
        return prices[n // 2]
    return (prices[n // 2 - 1] + prices[n // 2]) / 2
