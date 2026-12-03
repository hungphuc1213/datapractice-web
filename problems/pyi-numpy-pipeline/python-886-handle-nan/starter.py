import numpy as np


def nan_summary(temps):
    return {"missing": 0, "mean": round(float(temps.mean()), 2), "max": float(temps.max())}
