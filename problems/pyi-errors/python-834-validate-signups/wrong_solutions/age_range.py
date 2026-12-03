# Expected verdict: WA
# Bug: age check uses 15 <= age < 100 (accepts 15, rejects 100)
# Bug (vi): kiểm tuổi bằng 15 <= age < 100 (nhận 15, loại 100)
def validate_forms(forms):
    out = []
    for f in forms:
        p = []
        if f["email"] is None or "@" not in f["email"] or f["email"].split("@")[1] == "":
            p.append("email")
        if f["phone"] is None or len(f["phone"]) != 10 or not f["phone"].isdigit():
            p.append("phone")
        if f["age"] is None or not 15 <= f["age"] < 100:
            p.append("age")
        out.append(",".join(p) or "ok")
    return out
