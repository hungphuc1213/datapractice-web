import numpy as np
import pandas as pd


def solve(class_attendance):
    out = class_attendance.pivot_table(index="gym", columns="class_type", values="visits", aggfunc="sum", fill_value=0)
    out.columns.name = None
    return out.reset_index()
