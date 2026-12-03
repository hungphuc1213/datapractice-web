def attainment(actual, target):
    if target == 0:
        return None
    return round(actual / target, 3)


def attainments(reps):
    return {r["name"]: attainment(r["actual"], r["target"]) for r in reps}
