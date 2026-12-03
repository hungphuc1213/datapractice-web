# Expected verdict: WA
# Bug: takes the money from a even when b does not exist
# Bug (vi): trừ tiền của a kể cả khi b không tồn tại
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
        if a not in self.accounts:
            return "unknown_account"
        if self.accounts[a] < amount:
            return "insufficient"
        self.accounts[a] -= amount
        if b not in self.accounts:
            return "unknown_account"
        self.accounts[b] += amount
        return "ok"

    def balances(self):
        return {n: self.accounts[n] for n in sorted(self.accounts)}
