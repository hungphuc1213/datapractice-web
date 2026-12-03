def parse_txn_amounts(txns):
    out = []
    for t in txns:
        try:
            out.append(int(t["amount"]))
        except ValueError:
            out.append(None)
    return out
