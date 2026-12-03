# Expected verdict: WA
# Bug: uses the first and last item instead of min and max
# Bug (vi): dùng phần tử đầu và cuối thay vì min và max
def price_range(prices):
    return (prices[0], prices[-1], prices[-1] - prices[0])
