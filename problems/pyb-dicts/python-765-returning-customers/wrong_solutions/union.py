# Expected verdict: WA
# Bug: uses | (union) for returning customers
# Bug (vi): dùng | (hợp) cho khách quay lại
def customer_flow(march, april):
    m, a = set(march), set(april)
    return {"returning": len(m | a), "new": len(a - m), "lost": len(m - a)}
