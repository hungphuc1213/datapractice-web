# Expected verdict: WA
# Bug: applies the rule to the first price only
# Bug (vi): chỉ áp quy tắc cho giá đầu tiên
def apply_rule(prices, rule):
    return [round(rule(prices[0]))] + prices[1:]
