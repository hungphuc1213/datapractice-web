# Expected verdict: WA
# Bug: Looks at each hour alone: the queue of the hour before vanishes
# Bug (vi): Xét riêng từng giờ: hàng đợi của giờ trước biến mất
import numpy as np
import pandas as pd


def solve(hours):
    d = hours.sort_values(["visit_date", "hour"]).reset_index(drop=True)
    d["capacity"] = d["doctors"] * 4
    waiting, treated = [], []
    queue, today = 0, None
    for row in d.itertuples():
        if True:
            queue, today = 0, row.visit_date
        seen = min(queue + row.arrivals, row.capacity)
        queue = queue + row.arrivals - seen
        treated.append(seen)
        waiting.append(queue)
    d["treated"] = treated
    d["waiting_end"] = waiting
    d["wait_estimate_min"] = (d["waiting_end"] / d["capacity"] * 60).round(0)
    return d[["visit_date", "hour", "arrivals", "capacity", "treated", "waiting_end", "wait_estimate_min"]]
