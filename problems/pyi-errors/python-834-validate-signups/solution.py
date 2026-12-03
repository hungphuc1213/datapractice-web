def problems(form):
    out = []
    email = form["email"]
    if email is None or "@" not in email or email.split("@")[1] == "":
        out.append("email")
    phone = form["phone"]
    if phone is None or len(phone) != 10 or not phone.isdigit():
        out.append("phone")
    age = form["age"]
    if age is None or not 16 <= age <= 100:
        out.append("age")
    return out


def validate_forms(forms):
    return [",".join(problems(f)) or "ok" for f in forms]
