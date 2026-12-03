# Expected verdict: WA
# Bug: status uses `and` instead of `or`
# Bug (vi): status dùng `and` thay vì `or`
import numpy as np


def cold_chain_report(readings):
    g = {}
    for r in readings:
        g.setdefault(r["warehouse"], []).append(np.nan if r["temp"] is None else r["temp"])
    out = []
    for w in sorted(g):
        a = np.array(g[w], dtype=float)
        miss = int(np.isnan(a).sum())
        ok = a[~np.isnan(a)]
        al = int(((ok < 2) | (ok > 8)).sum())
        out.append({"warehouse": w, "readings": int(a.size), "missing": miss, "mean": round(float(ok.mean()), 2),
                    "max": float(ok.max()), "alerts": al, "status": "CHECK" if al > 2 and miss > 1 else "OK"})
    return out
