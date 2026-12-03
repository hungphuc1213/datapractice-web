# Expected verdict: WA
# Bug: checks warning before alert: alerts are labelled warning
# Bug (vi): kiểm warning trước alert: các alert bị gắn nhãn warning
import numpy as np


def temp_labels(temps):
    warning = (temps < 2) | (temps > 8)
    alert = (temps < 0) | (temps > 10)
    return np.where(warning, "warning", np.where(alert, "alert", "ok")).tolist()
