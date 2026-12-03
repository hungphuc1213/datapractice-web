def out_of_range(temps):
    mask = (temps < 2) | (temps > 8)
    count = int(mask.sum())
    return (count, round(100 * count / temps.size, 1))
