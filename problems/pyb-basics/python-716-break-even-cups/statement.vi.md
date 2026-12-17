# Số ly cần bán để hòa vốn

> Chủ đề: **Python cơ bản: biến, kiểu dữ liệu & toán tử** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

BeanBox phải bán bao nhiêu ly trong tháng để bù đủ chi phí cố định?

## Hàm cần viết

```python
def break_even(fixed_cost, price, unit_cost):
    ...
```

## Đối số

- **`fixed_cost`**: một giá trị (int): tiền thuê + lương của tháng (VND)
- **`price`**: một giá trị (int): giá bán một ly
- **`unit_cost`**: một giá trị (int): chi phí nguyên liệu một ly

## Yêu cầu

- Lãi mỗi ly = price − unit_cost.
- Số ly cần bán = fixed_cost / lãi mỗi ly, làm tròn **lên** (không bán được 0.3 ly, làm tròn xuống thì không đủ bù chi phí).
- Gợi ý: `math.ceil()`.

## Giá trị trả về

Một số `int`: số ly cần bán.

## Ví dụ (Test case 1)

```python
fixed_cost = 23601000
price = 46000
unit_cost = 12000

>>> break_even(fixed_cost, price, unit_cost)
695
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
