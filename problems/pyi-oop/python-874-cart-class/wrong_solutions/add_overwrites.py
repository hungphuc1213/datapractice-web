# Expected verdict: WA
# Bug: add() replaces the quantity instead of adding
# Bug (vi): add() thay thế số lượng thay vì cộng dồn
class Cart:
    def __init__(self):
        self.items = {}

    def add(self, sku, price, qty):
        self.items[sku] = (price, qty)

    def remove(self, sku, qty):
        if sku in self.items:
            p, c = self.items[sku]
            if c - qty <= 0:
                del self.items[sku]
            else:
                self.items[sku] = (p, c - qty)

    def total(self):
        return sum(p * q for p, q in self.items.values())
