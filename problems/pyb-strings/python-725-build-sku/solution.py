def build_skus(products):
    skus = []
    for p in products:
        sku = f"{p['category'][:3]}-{p['size']}-{p['color'][:3]}"
        skus.append(sku.upper())
    return skus
