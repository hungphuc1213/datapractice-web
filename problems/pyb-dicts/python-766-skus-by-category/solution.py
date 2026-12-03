def skus_by_category(catalog):
    groups = {}
    for sku, cat in catalog.items():
        if cat not in groups:
            groups[cat] = []
        groups[cat].append(sku)
    return {cat: sorted(groups[cat]) for cat in sorted(groups)}
