# Expected verdict: WA
# Bug: forgets to remove VAT from the profit
# Bug (vi): quên trừ VAT khỏi lợi nhuận
def day_summary(price, cups, cost_per_cup, vat_rate):
    revenue = price * cups
    vat = round(revenue - revenue / (1 + vat_rate))
    profit = revenue - cost_per_cup * cups
    return {"revenue": revenue, "vat": vat, "profit": profit}
