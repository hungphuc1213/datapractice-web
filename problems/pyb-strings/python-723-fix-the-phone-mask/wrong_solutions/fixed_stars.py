# Expected verdict: WA
# Bug: always 3 stars: the masked number is shorter than the phone number
# Bug (vi): luôn 3 dấu sao: số đã che ngắn hơn số gốc
def mask_phones(phones):
    return ["***" + p[-3:] for p in phones]
