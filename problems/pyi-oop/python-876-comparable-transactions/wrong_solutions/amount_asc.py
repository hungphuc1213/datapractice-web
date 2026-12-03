# Expected verdict: WA
# Bug: sort key (date, amount): smallest first on the same date
# Bug (vi): khóa sắp (date, amount): cùng ngày thì nhỏ trước
from dataclasses import dataclass, field


@dataclass(order=True)
class Transaction:
    sort_key: tuple = field(init=False, repr=False)
    txn_id: str = field(compare=False)
    date: str = field(compare=False)
    amount: int = field(compare=False)

    def __post_init__(self):
        self.sort_key = (self.date, self.amount)
