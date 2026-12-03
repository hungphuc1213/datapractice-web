# Expected verdict: WA
# Bug: only accepts 'VND' in upper case
# Bug (vi): chỉ nhận 'VND' viết hoa
def check_rows(rows):
    out = []
    for r in rows:
        reason, amount = None, None
        if r["amount"] is None:
            reason = "missing_amount"
        else:
            try:
                amount = int(r["amount"])
                if amount < 0:
                    reason = "negative"
                elif r["currency"] != "VND":
                    reason = "currency"
            except ValueError:
                reason = "not_a_number"
        if reason:
            amount = None
        out.append({"row_id": r["row_id"], "status": "ok" if reason is None else "bad", "amount": amount, "reason": reason})
    return out
