def with_vat(prices):
    result = []
    for p in prices:
        result.append(round(p * 1.1))
    return result
