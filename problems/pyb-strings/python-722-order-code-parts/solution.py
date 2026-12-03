def code_parts(codes):
    result = []
    for c in codes:
        city, number, warehouse = c.split("-")
        result.append((city, int(number), warehouse))
    return result
