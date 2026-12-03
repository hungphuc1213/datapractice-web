# Expected verdict: WA
# Bug: checks the currency before the amount
# Bug (vi): kiểm loại tiền trước số tiền
def check_rows(rows):
    out = []
    for r in rows:
        reason, amount = None, None
        if r["currency"] is None or r["currency"].upper() != "VND":
            reason = "currency"
        elif r["amount"] is None:
            reason = "missing_amount"
        else:
            try:
                amount = int(r["amount"])
                reason = "negative" if amount < 0 else None
            except ValueError:
                reason = "not_a_number"
        if reason:
            amount = None
        out.append({"row_id": r["row_id"], "status": "ok" if reason is None else "bad", "amount": amount, "reason": reason})
    return out
