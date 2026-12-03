# Expected verdict: WA
# Bug: p[:3] keeps the first 3 digits instead of the last 3
# Bug (vi): p[:3] giữ 3 số đầu thay vì 3 số cuối
def mask_phones(phones):
    masked = []
    for p in phones:
        masked.append("*" * (len(p) - 3) + p[:3])
    return masked
