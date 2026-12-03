# Expected verdict: WA
# Bug: keeps the 84 country code (11 digits are rejected)
# Bug (vi): giữ mã quốc gia 84 (11 chữ số bị loại)
import re


def normalise_phones(phones):
    out = []
    for p in phones:
        d = re.sub(r"\D", "", p)
        out.append(d if re.fullmatch(r"0[35789]\d{8}", d) else None)
    return out
