# Expected verdict: WA
# Bug: Lets free capacity of the early morning reduce the later queue
# Bug (vi): Để phần rảnh buổi sáng sớm trừ vào hàng đợi về sau
import numpy as np
import pandas as pd


def solve(hours):
    d = hours.sort_values(["visit_date", "hour"]).reset_index(drop=True)
    d["capacity"] = d["doctors"] * 4
    waiting, treated = [], []
    queue, today = 0, None
    for row in d.itertuples():
        if row.visit_date != today:
            queue, today = 0, row.visit_date
        seen = row.capacity
        queue = queue + row.arrivals - seen
        treated.append(seen)
        waiting.append(queue)
    d["treated"] = treated
    d["waiting_end"] = waiting
    d["wait_estimate_min"] = (d["waiting_end"] / d["capacity"] * 60).round(0)
    return d[["visit_date", "hour", "arrivals", "capacity", "treated", "waiting_end", "wait_estimate_min"]]
