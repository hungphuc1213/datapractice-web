# Expected verdict: WA
# Bug: allows transfers larger than the balance
# Bug (vi): cho phép chuyển nhiều hơn số dư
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
        self.accounts[a] -= amount
        self.accounts[b] += amount
        return "ok"

    def balances(self):
        return {n: self.accounts[n] for n in sorted(self.accounts)}
