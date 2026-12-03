def audit(orders):
    return {
        "all_paid": all(o["paid"] for o in orders),
        "any_unshipped": any(not o["shipped"] for o in orders),
        "paid_not_shipped": [o["order_id"] for o in orders if o["paid"] and not o["shipped"]],
    }
