def parse_amount(text):
    s = text.strip().replace("VND", "").replace("đ", "").strip()
    if s.endswith(".00"):
        s = s[:-3]
    s = s.replace(".", "").replace(",", "")
    try:
        return int(s)
    except ValueError:
        return None


def parse_amounts(texts):
    return [parse_amount(t) for t in texts]
