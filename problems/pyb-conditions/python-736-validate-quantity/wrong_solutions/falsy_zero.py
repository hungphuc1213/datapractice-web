# Expected verdict: WA
# Bug: `if not q` treats 0 as missing (0 is falsy)
# Bug (vi): `if not q` coi 0 là trống (0 là falsy)
def check_quantities(quantities):
    labels = []
    for q in quantities:
        if not q:
            labels.append("missing")
        elif q < 0:
            labels.append("invalid")
        else:
            labels.append("ok")
    return labels
