# Expected verdict: WA
# Bug: compares the raw type: 'TopUp ' and 'PAY' become bad types
# Bug (vi): so sánh loại gốc: 'TopUp ' và 'PAY' bị coi là loại lỗi
def clean_summary(txns):
    out = {"clean": 0, "bad_type": 0, "bad_amount": 0, "topup": 0, "pay": 0, "refund": 0}
    for t in txns:
        kind = t["type"]
        if kind not in ("topup", "pay", "refund"):
            out["bad_type"] += 1
            continue
        try:
            amount = int(t["amount"])
        except (ValueError, TypeError):
            out["bad_amount"] += 1
            continue
        out["clean"] += 1
        out[kind] += amount
    out["net"] = out["topup"] - out["pay"] + out["refund"]
    return out
