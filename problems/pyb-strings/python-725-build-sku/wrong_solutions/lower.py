# Expected verdict: WA
# Bug: forgets .upper(): 'shi-m-bla'
# Bug (vi): quên .upper(): 'shi-m-bla'
def build_skus(products):
    return [f"{p['category'][:3]}-{p['size']}-{p['color'][:3]}" for p in products]
