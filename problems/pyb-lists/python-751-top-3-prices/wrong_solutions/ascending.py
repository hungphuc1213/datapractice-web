# Expected verdict: WA
# Bug: forgets reverse=True: returns the 3 cheapest books
# Bug (vi): quên reverse=True: trả về 3 cuốn rẻ nhất
def top3(prices):
    return sorted(prices)[:3]
