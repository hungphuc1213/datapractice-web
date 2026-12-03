## Approach

1. Write one helper that returns the list of problems of a form.
2. Check `None` first in every rule.
3. `','.join(list) or 'ok'` gives 'ok' for an empty list.

## Reference solution

```python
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
```

## Common mistakes

- only checks that '@' is present ('an@' passes)
- age check uses 15 <= age < 100 (accepts 15, rejects 100)

## Try it yourself

Close this tab, rewrite `validate_forms` from memory, **Run** it on the sample data and **Submit**.
