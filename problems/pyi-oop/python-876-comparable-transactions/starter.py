from dataclasses import dataclass, field


@dataclass(order=True)
class Transaction:
    txn_id: str
    date: str
    amount: int
