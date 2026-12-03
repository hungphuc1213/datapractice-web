def shipping_fees(order_values):
    fees = []
    for v in order_values:
        if v >= 300000:
            fees.append(0)
        else:
            fees.append(30000)
    return fees
