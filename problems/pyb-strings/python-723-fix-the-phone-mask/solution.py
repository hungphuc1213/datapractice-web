def mask_phones(phones):
    masked = []
    for p in phones:
        masked.append("*" * (len(p) - 3) + p[-3:])
    return masked
