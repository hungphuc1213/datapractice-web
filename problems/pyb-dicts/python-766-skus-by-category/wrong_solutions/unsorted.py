# Expected verdict: WA
# Bug: does not sort categories and codes
# Bug (vi): không sắp xếp nhóm và mã
def skus_by_category(catalog):
    groups = {}
    for sku, cat in catalog.items():
        groups.setdefault(cat, []).append(sku)
    return groups
