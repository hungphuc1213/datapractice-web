# Expected verdict: WA
# Bug: accepts any number of digits (\d+)
# Bug (vi): chấp nhận số chữ số bất kỳ (\d+)
import re


def order_codes(messages):
    return [c for m in messages for c in re.findall(r"SS-\d+", m)]
