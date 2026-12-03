## Hướng làm

1. Kiểm từ ngưỡng cao xuống thấp.
2. Dùng `>=` để giá trị đúng ngưỡng nhận hạng cao hơn.

## Lời giải mẫu

```python
def kpi_grades(attainments):
    grades = []
    for a in attainments:
        if a >= 1.0:
            grades.append("A")
        elif a >= 0.9:
            grades.append("B")
        elif a >= 0.75:
            grades.append("C")
        else:
            grades.append("D")
    return grades
```

## Lỗi thường gặp

- dùng > ở các ngưỡng: đúng 100% thành B
- so sánh với 100 / 90 / 75 như thể giá trị là phần trăm

## Tự làm lại

Đóng tab này, tự viết lại hàm `kpi_grades` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
