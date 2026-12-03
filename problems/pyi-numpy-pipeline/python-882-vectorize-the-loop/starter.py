def to_fahrenheit(temps):
    result = []
    for c in temps:
        result.append(round(c * 9 / 5 + 32, 1))
    return result
