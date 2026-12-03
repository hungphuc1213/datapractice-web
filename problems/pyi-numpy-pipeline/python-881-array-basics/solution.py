def temp_stats(temps):
    return (int(temps.size), round(float(temps.mean()), 2), float(temps.min()), float(temps.max()))
