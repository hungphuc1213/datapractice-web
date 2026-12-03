# Expected verdict: WA
# Bug: uses any() for all_paid
# Bug (vi): dùng any() cho all_paid
def audit(orders):
    return {"all_paid": any(o["paid"] for o in orders), "any_unshipped": any(not o["shipped"] for o in orders),
            "paid_not_shipped": [o["order_id"] for o in orders if o["paid"] and not o["shipped"]]}
