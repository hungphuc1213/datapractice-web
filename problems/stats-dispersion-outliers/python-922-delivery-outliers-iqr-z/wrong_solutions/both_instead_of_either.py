# Expected verdict: WA
# Bug: Keeps only orders flagged by both rules (AND) instead of at least one (OR)
# Bug (vi): Chỉ giữ đơn bị cả hai quy tắc gắn cờ (AND) thay vì ít nhất một quy tắc (OR)
import numpy as np
import pandas as pd


def solve(deliveries):
    m = deliveries["minutes"]
    q1, q3 = m.quantile(0.25), m.quantile(0.75)
    iqr = q3 - q1
    z = (m - m.mean()) / m.std()
    out = deliveries.assign(
        iqr_flag=((m < q1 - 1.5 * iqr) | (m > q3 + 1.5 * iqr)).astype(int),
        z_flag=(z.abs() > 2.5).astype(int),
    )
    out = out[(out["iqr_flag"] == 1) & (out["z_flag"] == 1)]
    return out[["order_id", "minutes", "iqr_flag", "z_flag"]].sort_values("order_id")
