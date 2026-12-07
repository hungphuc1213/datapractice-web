# Lỗi & kiểm tra dữ liệu

Dữ liệu thực tế luôn bẩn: ô trống, số tiền `"N/A"`, merchant mới chưa có giao dịch nào. Code phân tích tốt lường trước điều đó, xử lý có chủ đích và báo cáo những gì đã loại bỏ thay vì dừng chương trình hoặc âm thầm tạo ra số sai.

## 1. try / except

![Luồng chạy của try / except / else / finally](/lessons/pyi-errors/try-except-flow.svg)

```python
try:
    rate = success / total
except ZeroDivisionError:
    rate = None
```

Python chạy khối `try`; nếu xảy ra đúng exception được nêu, nó nhảy sang `except`. Giữ khối `try` thật nhỏ: chỉ dòng có thể lỗi.

## 2. Bắt đúng loại exception

| Exception | Nguyên nhân thường gặp |
|---|---|
| `ValueError` | `int("N/A")`, đúng kiểu nhưng sai nội dung |
| `TypeError` | `int(None)`, `"a" + 1` |
| `KeyError` | `row["amout"]` (khóa không tồn tại) |
| `ZeroDivisionError` | chia cho 0 |

`except:` trống bắt **mọi thứ**, kể cả lỗi gõ sai của chính bạn. Khi đó code "chạy được" nhưng trả về `None` cho mọi dòng. Luôn nêu tên exception: `except ValueError:` hoặc `except (ValueError, TypeError):`.

## 3. else và finally

```python
try:
    amount = int(text)
except ValueError:
    amount = None
else:
    print("parsed")     # chỉ chạy khi không có exception
finally:
    print("always runs")
```

## 4. Raise exception

Hàm không làm được việc của nó nên **raise**, để nơi gọi quyết định hiển thị gì:

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    return balance - amount
```

## 5. Exception tự định nghĩa

```python
class InsufficientBalance(Exception):
    pass

raise InsufficientBalance(f"balance {balance} < {amount}")
```

Một class riêng giúp nơi gọi bắt đúng lỗi nghiệp vụ này: `except InsufficientBalance:`.

## 6. Kiểm tra từng dòng dữ liệu

Khi nhập dữ liệu, kiểm từng quy tắc theo thứ tự cố định và dừng ở lỗi đầu tiên:

![Tách dòng hợp lệ và không hợp lệ](/lessons/pyi-errors/validate-rows.svg)

```python
def check_row(r):
    if r["amount"] is None:
        return None, "missing_amount"
    try:
        amount = int(r["amount"])
    except ValueError:
        return None, "not_a_number"
    if amount < 0:
        return None, "negative"
    return amount, None
```

Trả lý do kèm theo dòng: một báo cáo nói *"loại 12 dòng: 8 not_a_number, 4 negative"* hữu ích hơn nhiều so với việc chương trình dừng.

## Ghi nhớ

- Khối `try` nhỏ, exception có tên.
- Không bao giờ dùng `except:` trống.
- `raise` lỗi khi hàm không làm được việc; tự định nghĩa exception cho lỗi nghiệp vụ.
- Kiểm quy tắc theo thứ tự và ghi lý do cho mọi dòng bị loại.
