# Expected verdict: WA
# Bug: divides by the price instead of the profit per cup
# Bug (vi): chia cho giá bán thay vì lãi mỗi ly
import math


def break_even(fixed_cost, price, unit_cost):
    return math.ceil(fixed_cost / price)
