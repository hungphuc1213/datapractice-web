import re


def order_codes(messages):
    codes = []
    for m in messages:
        codes.extend(re.findall(r"\bSS-\d{6}\b", m))
    return codes
