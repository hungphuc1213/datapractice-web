def apply_rule(prices, rule):
    return [round(rule(p)) for p in prices]
