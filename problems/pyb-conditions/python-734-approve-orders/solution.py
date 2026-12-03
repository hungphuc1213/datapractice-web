def approve(orders):
    return [o["paid"] and (o["in_stock"] or o["backorder_ok"]) for o in orders]
