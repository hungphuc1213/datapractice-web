# Expected verdict: WA
# Bug: groups[cat] = sku keeps only the last code of each category
# Bug (vi): groups[cat] = sku chỉ giữ mã cuối của mỗi nhóm
def skus_by_category(catalog):
    groups = {}
    for sku, cat in catalog.items():
        groups[cat] = [sku]
    return {c: groups[c] for c in sorted(groups)}
