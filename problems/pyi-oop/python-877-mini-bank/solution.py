class Bank:
    def __init__(self):
        self.accounts = {}

    def open(self, name, amount):
        self.accounts[name] = amount
        return "ok"

    def deposit(self, name, amount):
        self.accounts[name] += amount
        return "ok"

    def transfer(self, a, b, amount):
        if a not in self.accounts or b not in self.accounts:
            return "unknown_account"
        if self.accounts[a] < amount:
            return "insufficient"
        self.accounts[a] -= amount
        self.accounts[b] += amount
        return "ok"

    def balances(self):
        return {n: self.accounts[n] for n in sorted(self.accounts)}
