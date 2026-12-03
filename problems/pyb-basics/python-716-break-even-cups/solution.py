import math


def break_even(fixed_cost, price, unit_cost):
    profit_per_cup = price - unit_cost
    return math.ceil(fixed_cost / profit_per_cup)
