import re


def normalise(phone):
    digits = re.sub(r"\D", "", phone)
    if digits.startswith("84"):
        digits = "0" + digits[2:]
    if re.fullmatch(r"0[35789]\d{8}", digits):
        return digits
    return None


def normalise_phones(phones):
    return [normalise(p) for p in phones]
