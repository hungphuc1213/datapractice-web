import numpy as np


def to_fahrenheit(temps):
    return np.round(temps * 9 / 5 + 32, 1).tolist()
