def clean_names(names):
    cleaned = []
    for name in names:
        cleaned.append(" ".join(name.split()).title())
    return cleaned
