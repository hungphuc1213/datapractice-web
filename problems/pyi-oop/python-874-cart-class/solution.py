class Cart:
    def __init__(self):
        self.items = {}

    def add(self, sku, price, qty):
        current = self.items.get(sku, (price, 0))[1]
        self.items[sku] = (price, current + qty)

    def remove(self, sku, qty):
        if sku not in self.items:
            return
        price, current = self.items[sku]
        if current - qty <= 0:
            del self.items[sku]
        else:
            self.items[sku] = (price, current - qty)

    def total(self):
        return sum(price * qty for price, qty in self.items.values())
