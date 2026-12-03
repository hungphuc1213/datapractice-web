# Expected verdict: WA
# Bug: uses re.IGNORECASE: 'ss-123456' is accepted
# Bug (vi): dùng re.IGNORECASE: chấp nhận cả 'ss-123456'
import re


def order_codes(messages):
    return [c for m in messages for c in re.findall(r"\bSS-\d{6}\b", m, re.IGNORECASE)]
