# Expected verdict: WA
# Bug: only checks that '@' is present ('an@' passes)
# Bug (vi): chỉ kiểm có '@' ('an@' vẫn qua)
def validate_forms(forms):
    out = []
    for f in forms:
        p = []
        if f["email"] is None or "@" not in f["email"]:
            p.append("email")
        if f["phone"] is None or len(f["phone"]) != 10 or not f["phone"].isdigit():
            p.append("phone")
        if f["age"] is None or not 16 <= f["age"] <= 100:
            p.append("age")
        out.append(",".join(p) or "ok")
    return out
