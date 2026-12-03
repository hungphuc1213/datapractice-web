def brand_report(products):
    totals = {}
    counts = {}
    for p in products:
        if p["rating"] >= 4.0:
            if p["brand"] not in totals:
                totals[p["brand"]] = 0
                counts[p["brand"]] = 0
            totals[p["brand"]] += p["price"]
            counts[p["brand"]] += 1
    result = {}
    for b in sorted(totals):
        result[b] = round(totals[b] / counts[b])
    return result
