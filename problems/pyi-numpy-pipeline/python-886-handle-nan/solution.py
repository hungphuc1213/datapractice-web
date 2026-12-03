import numpy as np


def nan_summary(temps):
    return {"missing": int(np.isnan(temps).sum()), "mean": round(float(np.nanmean(temps)), 2), "max": float(np.nanmax(temps))}
