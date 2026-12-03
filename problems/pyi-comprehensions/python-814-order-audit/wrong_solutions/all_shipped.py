# Expected verdict: WA
# Bug: any_unshipped computed as not any(shipped)
# Bug (vi): any_unshipped tính bằng not any(shipped)
def audit(orders):
    return {"all_paid": all(o["paid"] for o in orders), "any_unshipped": not any(o["shipped"] for o in orders),
            "paid_not_shipped": [o["order_id"] for o in orders if o["paid"] and not o["shipped"]]}
