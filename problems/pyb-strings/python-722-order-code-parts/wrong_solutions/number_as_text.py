# Expected verdict: WA
# Bug: keeps the order number as text '00123'
# Bug (vi): giữ số đơn dạng chữ '00123'
def code_parts(codes):
    return [tuple(c.split("-")) for c in codes]
