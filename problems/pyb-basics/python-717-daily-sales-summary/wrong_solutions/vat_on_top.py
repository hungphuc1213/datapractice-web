# Expected verdict: WA
# Bug: computes VAT as revenue × rate, as if prices excluded VAT
# Bug (vi): tính VAT bằng revenue × thuế suất, như thể giá chưa gồm VAT
def day_summary(price, cups, cost_per_cup, vat_rate):
    revenue = price * cups
    vat = round(revenue * vat_rate)
    profit = revenue - vat - cost_per_cup * cups
    return {"revenue": revenue, "vat": vat, "profit": profit}
