# Expected verdict: WA
# Bug: swaps new and lost (march - april is lost, not new)
# Bug (vi): đảo new và lost (march - april là khách rời đi, không phải khách mới)
def customer_flow(march, april):
    m, a = set(march), set(april)
    return {"returning": len(m & a), "new": len(m - a), "lost": len(a - m)}
