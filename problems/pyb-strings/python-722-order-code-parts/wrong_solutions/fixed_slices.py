# Expected verdict: WA
# Bug: slices a fixed length for the city (c[:2]): breaks for 3-letter cities like 'HCM'
# Bug (vi): cắt độ dài cố định cho thành phố (c[:2]): sai với thành phố 3 chữ như 'HCM'
def code_parts(codes):
    return [(c[:2], int(c.split("-")[1]), c[-1]) for c in codes]
