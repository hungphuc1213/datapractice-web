# Expected verdict: WA
# Bug: `except:` catches the KeyError of the typo `t['amout']`, so every row becomes None
# Bug (vi): `except:` bắt cả KeyError do gõ sai `t['amout']`, nên mọi dòng thành None
def parse_txn_amounts(txns):
    out = []
    for t in txns:
        try:
            out.append(int(t["amout"]))
        except:  # noqa: E722
            out.append(None)
    return out
