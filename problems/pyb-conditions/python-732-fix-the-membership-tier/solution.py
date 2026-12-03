def tiers(spends):
    result = []
    for s in spends:
        if s >= 10_000_000:
            result.append("Gold")
        elif s >= 5_000_000:
            result.append("Silver")
        else:
            result.append("Member")
    return result
