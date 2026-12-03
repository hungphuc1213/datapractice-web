# Expected verdict: WA
# Bug: does not check the 03/05/07/08/09 prefix
# Bug (vi): không kiểm đầu số 03/05/07/08/09
import re


def normalise_phones(phones):
    out = []
    for p in phones:
        d = re.sub(r"\D", "", p)
        d = "0" + d[2:] if d.startswith("84") else d
        out.append(d if len(d) == 10 else None)
    return out
