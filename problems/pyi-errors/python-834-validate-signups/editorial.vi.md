## Hướng làm

1. Viết một hàm phụ trả về danh sách lỗi của một form.
2. Kiểm `None` trước trong mọi quy tắc.
3. `','.join(list) or 'ok'` cho 'ok' khi list rỗng.

## Lời giải mẫu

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

## Lỗi thường gặp

- chỉ kiểm có '@' ('an@' vẫn qua)
- kiểm tuổi bằng 15 <= age < 100 (nhận 15, loại 100)

## Tự làm lại

Đóng tab này, tự viết lại hàm `validate_forms` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
