# Expected verdict: WA
# Bug: axis=0 and axis=1 swapped
# Bug (vi): đảo axis=0 và axis=1
import numpy as np


def warehouse_means(grid):
    return {"by_warehouse": np.round(grid.mean(axis=0), 2).tolist(), "by_hour": np.round(grid.mean(axis=1), 2).tolist()}
