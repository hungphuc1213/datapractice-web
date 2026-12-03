def check_quantities(quantities):
    labels = []
    for q in quantities:
        if q is None:
            labels.append("missing")
        elif q <= 0:
            labels.append("invalid")
        else:
            labels.append("ok")
    return labels
