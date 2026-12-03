# Expected verdict: WA
# Bug: order=True without a sort key compares txn_id first
# Bug (vi): order=True không có khóa sắp xếp thì so sánh txn_id trước
from dataclasses import dataclass


@dataclass(order=True)
class Transaction:
    txn_id: str
    date: str
    amount: int
