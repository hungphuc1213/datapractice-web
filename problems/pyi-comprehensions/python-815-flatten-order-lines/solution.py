def order_lines(orders):
    return [
        (o["order_id"], item.split(":")[0], int(item.split(":")[1]))
        for o in orders
        for item in o["items"].split(";")
    ]
