def ranked_names(products):
    ordered = sorted(products, key=lambda p: (-p["rating"], p["price"]))
    return [p["name"] for p in ordered]
