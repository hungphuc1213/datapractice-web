# Expected verdict: WA
# Bug: remove() deletes the item whatever the quantity
# Bug (vi): remove() xóa luôn món bất kể số lượng
class Cart:
    def __init__(self):
        self.items = {}

    def add(self, sku, price, qty):
        self.items[sku] = (price, self.items.get(sku, (price, 0))[1] + qty)

    def remove(self, sku, qty):
        self.items.pop(sku, None)

    def total(self):
        return sum(p * q for p, q in self.items.values())
