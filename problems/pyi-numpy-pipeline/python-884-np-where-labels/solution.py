import numpy as np


def temp_labels(temps):
    alert = (temps < 0) | (temps > 10)
    warning = (temps < 2) | (temps > 8)
    return np.where(alert, "alert", np.where(warning, "warning", "ok")).tolist()
