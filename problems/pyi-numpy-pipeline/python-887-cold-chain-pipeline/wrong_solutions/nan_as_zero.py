# Expected verdict: WA
# Bug: treats missing readings as 0 °C (they become alerts and lower the mean)
# Bug (vi): coi số đo thiếu là 0 °C (thành alert và kéo trung bình xuống)
import numpy as np


def cold_chain_report(readings):
    g = {}
    for r in readings:
        g.setdefault(r["warehouse"], []).append(0.0 if r["temp"] is None else r["temp"])
    out = []
    for w in sorted(g):
        a = np.array(g[w], dtype=float)
        miss = sum(1 for r in readings if r["warehouse"] == w and r["temp"] is None)
        al = int(((a < 2) | (a > 8)).sum())
        out.append({"warehouse": w, "readings": int(a.size), "missing": miss, "mean": round(float(a.mean()), 2),
                    "max": float(a.max()), "alerts": al, "status": "CHECK" if al > 2 or miss > 1 else "OK"})
    return out
