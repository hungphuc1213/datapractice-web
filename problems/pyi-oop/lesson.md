# Classes & Objects

pandas DataFrames, datetime values and Counter are all objects: data plus the methods that work on it. Writing small classes yourself makes library code easier to read and lets you model business things such as an account, a cart or a bank.

## 1. A class and its objects

![A class and its objects](/lessons/pyi-oop/class-objects.svg)

```python
class Account:
    def __init__(self, owner, balance=0):   # runs when you create an object
        self.owner = owner                  # attributes: data stored on the object
        self.balance = balance

    def deposit(self, amount):              # method: a function that works on self
        self.balance += amount

acc = Account("An", 1_000_000)
acc.deposit(500_000)
acc.balance                                 # 1500000
```

`self` is the object the method is called on. `acc.deposit(500_000)` is `Account.deposit(acc, 500_000)`.

## 2. Methods protect the rules

```python
def withdraw(self, amount):
    if amount > self.balance:
        return False          # refuse, balance unchanged
    self.balance -= amount
    return True
```

Callers use the method instead of changing `balance` directly, so the rule lives in one place.

## 3. A readable __repr__

```python
def __repr__(self):
    return f"Account(owner={self.owner!r}, balance={self.balance:,})"
```

`repr()` and the notebook output use it instead of `<__main__.Account object at 0x...>`. `!r` adds quotes around text.

## 4. Instance vs class attributes

```python
class Account:
    history = []                  # class attribute: ONE list shared by every account (bug)

    def __init__(self, owner):
        self.history = []         # instance attribute: one list per account (correct)
```

Mutable values (lists, dicts) belong in `__init__`.

## 5. Inheritance

![Inheritance between classes](/lessons/pyi-oop/inheritance.svg)

```python
class SavingsAccount(Account):
    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)    # run the parent's setup first
        self.withdrawals = 0

    def withdraw(self, amount):             # override only what changes
        ...
```

A `SavingsAccount` is an `Account`: it inherits `deposit` and `balance`.

## 6. dataclasses

For classes that mainly hold data, `@dataclass` writes `__init__`, `__repr__` and `__eq__` for you:

```python
from dataclasses import dataclass, field

@dataclass(order=True)
class Transaction:
    sort_key: tuple = field(init=False, repr=False)
    txn_id: str = field(compare=False)
    date: str = field(compare=False)
    amount: int = field(compare=False)

    def __post_init__(self):
        self.sort_key = (self.date, -self.amount)
```

`order=True` compares fields in declaration order, so a computed `sort_key` first controls sorting.

## 7. Keep state consistent

In a method that changes several things (a transfer), validate everything first and only then change balances. A half-done transfer is worse than a refused one.

## Key takeaways

- `__init__` sets attributes on `self`; methods read and change them.
- Put business rules in methods; add `__repr__` for readable output.
- Mutable attributes go in `__init__`, not the class body.
- Inherit with `class Child(Parent)` and `super().__init__`; use `@dataclass` for data classes.
