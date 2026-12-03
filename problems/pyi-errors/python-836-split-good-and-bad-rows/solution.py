def check_row(r):
    if r["amount"] is None:
        return None, "missing_amount"
    try:
        amount = int(r["amount"])
    except ValueError:
        return None, "not_a_number"
    if amount < 0:
        return None, "negative"
    if r["currency"] is None or r["currency"].upper() != "VND":
        return None, "currency"
    return amount, None


def check_rows(rows):
    out = []
    for r in rows:
        amount, reason = check_row(r)
        out.append({"row_id": r["row_id"], "status": "ok" if reason is None else "bad", "amount": amount, "reason": reason})
    return out
