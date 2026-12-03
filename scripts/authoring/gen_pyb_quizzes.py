# scripts/authoring/gen_pyb_quizzes.py
"""Python for Beginner quizzes: per topic, quiz 1 = concepts (predict the output, explain the error),
quiz 2 = practice with drag-and-drop code ordering (Parsons problems) and trace questions.

Run: python scripts/authoring/gen_pyb_quizzes.py [problems_root]
"""

from __future__ import annotations

import sys
from pathlib import Path

import theory_quiz_lib
from theory_quiz_lib import order, write_quiz

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if ROOT is not None:
    theory_quiz_lib.ROOT = ROOT


def q(*a: object) -> tuple:
    return tuple(a)


write_quiz("pyb-basics", 1, "Values, types & operators", "Giá trị, kiểu dữ liệu & toán tử", [
    q("What is the type of `\"120\"`?", "Kiểu của `\"120\"` là gì?", ["int", "float", "str", "bool"], None, 2,
      "Anything in quotes is text (str), even if it looks like a number.", "Mọi thứ trong dấu nháy là chuỗi (str), kể cả khi trông giống số."),
    q("What does `17 // 5` return?", "`17 // 5` trả về gì?", ["3.4", "3", "2", "4"], None, 1,
      "`//` is whole division: 5 fits 3 times into 17.", "`//` là chia lấy phần nguyên: 17 chứa 5 được 3 lần."),
    q("What does `17 % 5` return?", "`17 % 5` trả về gì?", ["2", "3", "3.4", "0"], None, 0,
      "`%` is the remainder: 17 = 3 × 5 + 2.", "`%` là phần dư: 17 = 3 × 5 + 2."),
    q("`price * 1 - pct / 100` with price = 200000 and pct = 10 gives:", "`price * 1 - pct / 100` với price = 200000 và pct = 10 cho ra:",
      ["180000.0", "199999.9", "20000.0", "200000.1"], None, 1,
      "`*` and `/` run first: 200000 - 0.1. Write `price * (1 - pct / 100)` for a 10% discount.",
      "`*` và `/` tính trước: 200000 - 0.1. Viết `price * (1 - pct / 100)` để giảm 10%."),
    q("A function computes a total but has no `return`, only `print(total)`. What does a call return?",
      "Một hàm tính tổng nhưng không có `return`, chỉ `print(total)`. Lời gọi hàm trả về gì?",
      ["The total", "The text of the total", "None", "An error"], ["Giá trị tổng", "Chuỗi của tổng", "None", "Một lỗi"], 2,
      "Without `return`, every function returns `None`; print only shows text.", "Không có `return`, mọi hàm đều trả về `None`; print chỉ hiển thị chữ."),
])

write_quiz("pyb-basics", 2, "Practice: build the function", "Luyện tập: ghép hàm", [
    order("Put the lines in order to compute the price after VAT, rounded to whole đồng.",
          "Sắp xếp các dòng để tính giá sau VAT, làm tròn đến đồng.",
          ["def add_vat(amount):", "    with_vat = amount * 1.08", "    rounded = round(with_vat)", "    return rounded"],
          "Define the function, compute, round the final value, then return it.",
          "Định nghĩa hàm, tính toán, làm tròn giá trị cuối rồi return.", code=True),
    order("Order the lines of `pack_cups(cups, box_size)`, which returns full boxes and leftover cups.",
          "Sắp xếp các dòng của `pack_cups(cups, box_size)`, hàm trả về số hộp đầy và số ly lẻ.",
          ["def pack_cups(cups, box_size):", "    full_boxes = cups // box_size", "    cups_left = cups % box_size",
           "    return (full_boxes, cups_left)"],
          "`//` gives the whole boxes, `%` the remainder; both are returned in a tuple.",
          "`//` cho số hộp đầy, `%` cho phần dư; cả hai được trả về trong một tuple.", code=True),
    q("`int(\"12\") + int(\"30\")` returns:", "`int(\"12\") + int(\"30\")` trả về:", ["'1230'", "42", "'42'", "1230"], None, 1,
      "Both texts are converted to numbers before adding.", "Cả hai chuỗi được đổi thành số trước khi cộng."),
    q("Fixed cost 10,000,000 đ, profit 30,000 đ per cup: how many cups to break even?",
      "Chi phí cố định 10.000.000 đ, lãi 30.000 đ mỗi ly: cần bán bao nhiêu ly để hòa vốn?",
      ["333", "333.33", "334", "300"], None, 2,
      "10,000,000 / 30,000 = 333.33; you must round up (math.ceil) to cover the cost.",
      "10.000.000 / 30.000 = 333,33; phải làm tròn lên (math.ceil) mới đủ bù chi phí."),
    q("Which line rounds UP to the next whole number?", "Dòng nào làm tròn LÊN số nguyên kế tiếp?",
      ["round(x)", "int(x)", "math.ceil(x)", "math.floor(x)"], None, 2,
      "`math.ceil` always rounds up; `int` and `math.floor` round down; `round` goes to the nearest.",
      "`math.ceil` luôn làm tròn lên; `int` và `math.floor` làm tròn xuống; `round` làm tròn gần nhất."),
], ROOT)

write_quiz("pyb-strings", 1, "Strings", "Chuỗi", [
    q("`\"HCM-00123-B\"[:3]` returns:", "`\"HCM-00123-B\"[:3]` trả về:", ["'HCM-'", "'HCM'", "'CM-'", "'-B'"], None, 1,
      "Slices stop before the end index: characters 0, 1, 2.", "Cắt chuỗi dừng trước chỉ số cuối: ký tự 0, 1, 2."),
    q("`\"0912345678\"[-3:]` returns:", "`\"0912345678\"[-3:]` trả về:", ["'091'", "'678'", "'78'", "'8'"], None, 1,
      "Negative indexes count from the end: the last 3 characters.", "Chỉ số âm đếm từ cuối: 3 ký tự cuối."),
    q("After `name = \"  an  \"; name.strip()`, what is `name`?", "Sau `name = \"  an  \"; name.strip()`, `name` là gì?",
      ["'an'", "'  an  '", "None", "an error"], ["'an'", "'  an  '", "None", "một lỗi"], 1,
      "Strings are immutable: strip() returns a new string, which was not stored.", "Chuỗi bất biến: strip() trả về chuỗi mới nhưng không được gán lại."),
    q("`\" \".join(\"le   van  an\".split())` returns:", "`\" \".join(\"le   van  an\".split())` trả về:",
      ["'le   van  an'", "'levanan'", "'le van an'", "['le', 'van', 'an']"], None, 2,
      "split() without an argument drops every run of spaces; join glues the words with one space.",
      "split() không đối số bỏ mọi cụm khoảng trắng; join nối các từ bằng một khoảng trắng."),
    q("`f\"{1250000:,} đ\"` gives:", "`f\"{1250000:,} đ\"` cho ra:", ["'1250000 đ'", "'1,250,000 đ'", "'1.250.000 đ'", "'1,250,000.00 đ'"], None, 1,
      "The `,` format spec adds a comma every three digits.", "Định dạng `,` thêm dấu phẩy mỗi ba chữ số."),
])

write_quiz("pyb-strings", 2, "Practice: clean and format text", "Luyện tập: làm sạch và định dạng chuỗi", [
    order("Order the lines to clean a list of names (one space between words, capitalised words).",
          "Sắp xếp các dòng để làm sạch danh sách tên (một khoảng trắng giữa các từ, viết hoa chữ đầu).",
          ["def clean_names(names):", "    cleaned = []", "    for name in names:", "        one_space = \" \".join(name.split())",
           "        cleaned.append(one_space.title())", "    return cleaned"],
          "Create the result list, loop, clean each name, append it, and return after the loop.",
          "Tạo list kết quả, duyệt, làm sạch từng tên, thêm vào list và return sau vòng lặp.", code=True),
    order("Order the lines to extract the lower-case domain of each email.", "Sắp xếp các dòng để lấy tên miền (chữ thường) của từng email.",
          ["def domains(emails):", "    result = []", "    for e in emails:", "        domain = e.strip().lower().split(\"@\")[1]",
           "        result.append(domain)", "    return result"],
          "Clean the email, split on @, keep the part after it.", "Làm sạch email, tách theo @, giữ phần phía sau.", code=True),
    q("`\"ThreadLine\".lower().count(\"e\")` returns:", "`\"ThreadLine\".lower().count(\"e\")` trả về:", ["1", "2", "3", "0"], None, 1,
      "'threadline' contains two 'e'.", "'threadline' có hai chữ 'e'."),
    q("Which expression masks '0912345678' as '*******678'?", "Biểu thức nào che '0912345678' thành '*******678'?",
      ["'*' * 7 + p[:3]", "'*' * (len(p) - 3) + p[-3:]", "p.replace(p[:7], '*')", "'***' + p[-3:]"], None, 1,
      "Repeat '*' for every digit except the last 3, then add the last 3 digits.", "Lặp '*' cho mọi chữ số trừ 3 số cuối, rồi thêm 3 số cuối."),
    q("`\"Completed \" == \"completed\"` is:", "`\"Completed \" == \"completed\"` là:", ["True", "False"], None, 1,
      "Case and the trailing space differ; normalise with .strip().lower() before comparing.",
      "Khác chữ hoa và khoảng trắng cuối; hãy chuẩn hóa bằng .strip().lower() trước khi so sánh."),
], ROOT)

write_quiz("pyb-conditions", 1, "Conditions", "Điều kiện", [
    q("spend = 12,000,000. With `if spend >= 5_000_000: 'Silver' elif spend >= 10_000_000: 'Gold'`, the tier is:",
      "spend = 12.000.000. Với `if spend >= 5_000_000: 'Silver' elif spend >= 10_000_000: 'Gold'`, hạng là:",
      ["Gold", "Silver", "Both", "None"], None, 1,
      "if/elif stops at the first true condition: test the higher threshold first.", "if/elif dừng ở điều kiện đúng đầu tiên: hãy kiểm ngưỡng cao trước."),
    q("`True or False and False` evaluates to:", "`True or False and False` cho kết quả:", ["True", "False"], None, 0,
      "`and` runs first: True or (False and False) = True or False = True.", "`and` tính trước: True or (False and False) = True or False = True."),
    q("qty = 0. Which condition is True?", "qty = 0. Điều kiện nào đúng?", ["qty is None", "not qty", "qty > 0", "qty == None"], None, 1,
      "0 is falsy, so `not qty` is True — that is why it wrongly treats 0 as missing.", "0 là falsy nên `not qty` đúng — đó là lý do nó coi nhầm 0 là thiếu."),
    q("\"Free shipping from 300,000 đ\" is written as:", "\"Miễn phí giao hàng từ 300.000 đ\" được viết là:",
      ["value > 300000", "value >= 300000", "value == 300000", "value <= 300000"], None, 1,
      "\"From\" includes the boundary: >=.", "\"Từ\" bao gồm giá trị biên: >=."),
    q("Two separate `if` blocks follow each other. When both conditions are true:", "Hai khối `if` riêng đứng liền nhau. Khi cả hai điều kiện đều đúng:",
      ["Only the first runs", "Only the second runs", "Both run", "An error"], ["Chỉ khối đầu chạy", "Chỉ khối sau chạy", "Cả hai chạy", "Báo lỗi"], 2,
      "Separate ifs are independent; only an elif chain stops at the first match.", "Các if riêng độc lập; chỉ chuỗi elif mới dừng ở điều kiện đầu tiên."),
])

write_quiz("pyb-conditions", 2, "Practice: business rules", "Luyện tập: quy tắc kinh doanh", [
    order("Order the lines that label a quantity 'missing', 'invalid' or 'ok'.", "Sắp xếp các dòng gắn nhãn số lượng 'missing', 'invalid' hoặc 'ok'.",
          ["def label(q):", "    if q is None:", "        return \"missing\"", "    elif q <= 0:", "        return \"invalid\"", "    else:",
           "        return \"ok\""],
          "Check None first (comparing None with 0 fails), then the invalid values.", "Kiểm None trước (so sánh None với 0 sẽ lỗi), rồi đến giá trị không hợp lệ.", code=True),
    order("Order the lines: base fee by zone, then a surcharge for parcels heavier than 3 kg.",
          "Sắp xếp các dòng: phí cơ bản theo khu vực, rồi phụ phí cho kiện nặng hơn 3 kg.",
          ["def fee(zone, weight):", "    if zone == \"inner\":", "        fee = 15000", "    else:", "        fee = 25000", "    if weight > 3:",
           "        fee += 10000", "    return fee"],
          "The surcharge is a separate if after the zone choice.", "Phụ phí là một if riêng sau phần chọn khu vực.", code=True),
    q("paid=False, in_stock=False, backorder_ok=True. `paid and (in_stock or backorder_ok)` is:",
      "paid=False, in_stock=False, backorder_ok=True. `paid and (in_stock or backorder_ok)` là:", ["True", "False"], None, 1,
      "An unpaid order is never approved: False and anything = False.", "Đơn chưa thanh toán không bao giờ được duyệt: False and gì cũng là False."),
    q("Attainment 0.9 with grades A ≥ 1.0, B ≥ 0.9, C ≥ 0.75: the grade is", "Mức đạt 0.9 với A ≥ 1.0, B ≥ 0.9, C ≥ 0.75: xếp loại là",
      ["A", "B", "C", "D"], None, 1, "0.9 is on the B boundary, which belongs to B.", "0.9 đúng ngưỡng B, thuộc hạng B."),
    q("Which expression returns 0 for orders of 300,000 đ or more, else 30,000?", "Biểu thức nào trả về 0 cho đơn từ 300.000 đ, ngược lại 30.000?",
      ["0 if v > 300000 else 30000", "30000 if v >= 300000 else 0", "0 if v >= 300000 else 30000", "v >= 300000"], None, 2,
      "The one-line form is `A if condition else B`.", "Dạng một dòng là `A if điều_kiện else B`."),
], ROOT)

write_quiz("pyb-loops", 1, "Loops", "Vòng lặp", [
    q("`list(range(3))` is:", "`list(range(3))` là:", ["[1, 2, 3]", "[0, 1, 2]", "[0, 1, 2, 3]", "[3]"], None, 1,
      "range(n) starts at 0 and stops before n.", "range(n) bắt đầu từ 0 và dừng trước n."),
    q("What is printed?\n```\ntotal = 0\nfor s in [5, 10, 20]:\n    total = 0\n    total += s\nprint(total)\n```", "In ra gì?\n```\ntotal = 0\nfor s in [5, 10, 20]:\n    total = 0\n    total += s\nprint(total)\n```",
      ["35", "20", "0", "5"], None, 1, "total is reset inside the loop, so only the last item remains.", "total bị đặt lại trong vòng lặp nên chỉ còn phần tử cuối."),
    q("`for i, s in enumerate([7, 9], start=1)` gives the pairs:", "`for i, s in enumerate([7, 9], start=1)` cho các cặp:",
      ["(0, 7), (1, 9)", "(1, 7), (2, 9)", "(7, 1), (9, 2)", "(1, 9), (2, 7)"], None, 1, "start=1 numbers the items from 1.", "start=1 đánh số từ 1."),
    q("A `while` loop never ends when:", "Vòng lặp `while` chạy mãi khi:",
      ["it uses break", "nothing inside changes the condition", "it is inside a function", "it counts down"],
      ["có break", "không có gì bên trong làm thay đổi điều kiện", "nằm trong hàm", "đếm ngược"], 1,
      "The body must move towards making the condition false.", "Thân vòng lặp phải tiến dần đến khi điều kiện sai."),
    q("Finding the best day with `if v > best:` keeps, on ties:", "Tìm ngày tốt nhất bằng `if v > best:` thì khi bằng nhau sẽ giữ:",
      ["the first best day", "the last best day", "both", "none"], ["ngày tốt nhất đầu tiên", "ngày tốt nhất cuối cùng", "cả hai", "không ngày nào"], 0,
      "A later equal value is not strictly greater, so the first one stays.", "Giá trị bằng nhau xuất hiện sau không lớn hơn hẳn nên ngày đầu được giữ."),
])

write_quiz("pyb-loops", 2, "Practice: loops on sales data", "Luyện tập: vòng lặp trên dữ liệu bán hàng", [
    order("Order the lines of `running_total(sales)`.", "Sắp xếp các dòng của `running_total(sales)`.",
          ["def running_total(sales):", "    result = []", "    total = 0", "    for s in sales:", "        total += s", "        result.append(total)",
           "    return result"],
          "Initialise before the loop; add, then append, inside; return after.", "Khởi tạo trước vòng lặp; cộng rồi append bên trong; return sau cùng.", code=True),
    order("Order the lines of `first_below(sales, target)` (day numbers from 1, -1 if none).",
          "Sắp xếp các dòng của `first_below(sales, target)` (ngày đánh số từ 1, -1 nếu không có).",
          ["def first_below(sales, target):", "    for day, s in enumerate(sales, start=1):", "        if s < target:", "            return day",
           "    return -1"],
          "return inside the loop stops at the first match; the final return runs only when nothing matched.",
          "return trong vòng lặp dừng ở ngày đầu tiên thỏa; return cuối chỉ chạy khi không có ngày nào thỏa.", code=True),
    q("Trace: `b, m = 0, 0` then `while b < 25: b = b + 10; m += 1`. Final m is", "Lần theo: `b, m = 0, 0` rồi `while b < 25: b = b + 10; m += 1`. Giá trị cuối của m là",
      ["2", "3", "25", "30"], None, 1, "b goes 10, 20, 30: three iterations.", "b lần lượt là 10, 20, 30: ba lần lặp."),
    q("Week w (0-based) of a daily list is:", "Tuần w (bắt đầu từ 0) của list theo ngày là:",
      ["sales[w*7 : w*7 + 6]", "sales[w*7 : w*7 + 7]", "sales[w : w + 7]", "sales[7*w + 1 : 7*w + 8]"], None, 1,
      "Seven items starting at w*7; the end index is excluded.", "Bảy phần tử bắt đầu từ w*7; chỉ số cuối không được lấy."),
    q("Which statement leaves a loop immediately?", "Câu lệnh nào thoát vòng lặp ngay lập tức?", ["continue", "pass", "break", "else"], None, 2,
      "break exits the loop; continue skips to the next item.", "break thoát vòng lặp; continue chuyển sang phần tử kế tiếp."),
], ROOT)

write_quiz("pyb-lists", 1, "Lists & tuples", "List & tuple", [
    q("`x = [3, 1, 2]; x = x.sort()` — what is x?", "`x = [3, 1, 2]; x = x.sort()` — x là gì?", ["[1, 2, 3]", "[3, 2, 1]", "None", "[3, 1, 2]"], None, 2,
      ".sort() sorts in place and returns None, which is then stored in x.", ".sort() sắp tại chỗ và trả về None, rồi None được gán vào x."),
    q("`sorted([5, 9, 2], reverse=True)[:2]` is:", "`sorted([5, 9, 2], reverse=True)[:2]` là:", ["[9, 5]", "[2, 5]", "[5, 9]", "[9, 2]"], None, 0,
      "Sorted high to low, then the first two.", "Sắp từ cao xuống thấp rồi lấy hai phần tử đầu."),
    q("`a = [1, 2]; b = a; b.append(3)` — what is a?", "`a = [1, 2]; b = a; b.append(3)` — a là gì?", ["[1, 2]", "[1, 2, 3]", "[3]", "an error"], None, 1,
      "b is another name for the same list; use a.copy() for a real copy.", "b là tên khác của cùng một list; dùng a.copy() để có bản sao thật."),
    q("The median of [4, 1, 3, 2] is:", "Trung vị của [4, 1, 3, 2] là:", ["2", "2.5", "3", "1.5"], None, 1,
      "Sorted: [1, 2, 3, 4]; even count → average of 2 and 3.", "Sắp xếp: [1, 2, 3, 4]; số lượng chẵn → trung bình của 2 và 3."),
    q("`low, high = (59000, 499000)` is called:", "`low, high = (59000, 499000)` được gọi là:", ["slicing", "unpacking", "sorting", "indexing"],
      ["cắt đoạn", "unpacking (gán tách)", "sắp xếp", "truy cập chỉ số"], 1,
      "Each value of the tuple goes into one variable.", "Mỗi giá trị của tuple được gán vào một biến."),
])

write_quiz("pyb-lists", 2, "Practice: list recipes", "Luyện tập: công thức với list", [
    order("Order the lines that merge two catalogs without duplicates, keeping the first position.",
          "Sắp xếp các dòng gộp hai danh mục không trùng, giữ vị trí xuất hiện đầu tiên.",
          ["def merge(a, b):", "    merged = []", "    for t in a + b:", "        if t not in merged:", "            merged.append(t)", "    return merged"],
          "Only append a title that is not in the result yet.", "Chỉ thêm tên sách chưa có trong kết quả.", code=True),
    order("Order the lines of `median_price(prices)`.", "Sắp xếp các dòng của `median_price(prices)`.",
          ["def median_price(prices):", "    s = sorted(prices)", "    mid = len(s) // 2", "    if len(s) % 2 == 1:", "        return s[mid]",
           "    return (s[mid - 1] + s[mid]) / 2"],
          "Sort, find the middle, handle odd and even counts.", "Sắp xếp, tìm vị trí giữa, xử lý trường hợp lẻ và chẵn.", code=True),
    q("Which key sorts books by revenue (high first) then title (A→Z)?", "Khóa nào sắp sách theo doanh thu (cao trước) rồi theo tên (A→Z)?",
      ["key=lambda r: (r[1], r[0])", "key=lambda r: (-r[1], r[0])", "key=lambda r: (r[0], -r[1])", "key=lambda r: -r[0]"], None, 1,
      "Minus reverses the numbers only; the title stays ascending.", "Dấu trừ chỉ đảo chiều số; tên vẫn tăng dần."),
    q("Removing items from a list while looping over it:", "Xóa phần tử khỏi list khi đang duyệt nó:",
      ["is the fastest way to filter", "can skip the next item", "raises an error every time", "is required"],
      ["là cách lọc nhanh nhất", "có thể bỏ qua phần tử kế tiếp", "luôn báo lỗi", "là bắt buộc"], 1,
      "Items shift left after a removal, so the loop jumps over one.", "Các phần tử dịch sang trái sau khi xóa nên vòng lặp nhảy qua một phần tử."),
    q("`[129000, 89000][-1]` is:", "`[129000, 89000][-1]` là:", ["129000", "89000", "an error", "-1"], None, 1, "-1 is the last item.", "-1 là phần tử cuối."),
], ROOT)

write_quiz("pyb-dicts", 1, "Dictionaries & sets", "Dictionary & set", [
    q("`{'A': 1}['B']` gives:", "`{'A': 1}['B']` cho ra:", ["None", "0", "KeyError", "'B'"], None, 2,
      "A missing key raises KeyError; use .get('B', 0) for a default.", "Khóa không có gây KeyError; dùng .get('B', 0) để có giá trị mặc định."),
    q("`{'A': 1}.get('B', 0)` gives:", "`{'A': 1}.get('B', 0)` cho ra:", ["None", "0", "KeyError", "1"], None, 1,
      "get returns the default when the key is missing.", "get trả về giá trị mặc định khi thiếu khóa."),
    q("After counting `['a', 'b', 'a']` with `c[x] = c.get(x, 0) + 1`, c is:", "Sau khi đếm `['a', 'b', 'a']` bằng `c[x] = c.get(x, 0) + 1`, c là:",
      ["{'a': 1, 'b': 1}", "{'a': 2, 'b': 1}", "{'a': 2}", "{'b': 1, 'a': 2}"], None, 1,
      "Each occurrence adds 1; keys keep the order of first appearance.", "Mỗi lần xuất hiện cộng 1; khóa giữ thứ tự xuất hiện đầu tiên."),
    q("`{1, 2, 3} - {2, 3, 4}` is:", "`{1, 2, 3} - {2, 3, 4}` là:", ["{1}", "{4}", "{2, 3}", "{1, 4}"], None, 0,
      "Difference: in the first set but not the second.", "Hiệu: có trong tập thứ nhất nhưng không có trong tập thứ hai."),
    q("`len(set(['C1', 'C2', 'C1']))` is:", "`len(set(['C1', 'C2', 'C1']))` là:", ["3", "2", "1", "0"], None, 1,
      "The set keeps unique values only.", "Set chỉ giữ giá trị không trùng."),
])

write_quiz("pyb-dicts", 2, "Practice: count and group", "Luyện tập: đếm và gom nhóm", [
    order("Order the lines that total revenue per category.", "Sắp xếp các dòng tính tổng doanh thu theo nhóm hàng.",
          ["def revenue_by_category(orders):", "    totals = {}", "    for o in orders:", "        amount = o[\"qty\"] * o[\"price\"]",
           "        totals[o[\"category\"]] = totals.get(o[\"category\"], 0) + amount", "    return totals"],
          "Empty dict, loop, compute the amount, add it to the category's current total.", "Dict rỗng, duyệt, tính thành tiền, cộng vào tổng hiện tại của nhóm.", code=True),
    order("Order the lines that group product codes by category.", "Sắp xếp các dòng gom mã sản phẩm theo nhóm hàng.",
          ["def group(catalog):", "    groups = {}", "    for sku, cat in catalog.items():", "        if cat not in groups:", "            groups[cat] = []",
           "        groups[cat].append(sku)", "    return groups"],
          "Create the list the first time a category appears, then append.", "Tạo list khi gặp nhóm lần đầu, rồi append.", code=True),
    q("March {C1, C2}, April {C2, C3}: new customers in April are", "Tháng 3 {C1, C2}, tháng 4 {C2, C3}: khách mới trong tháng 4 là",
      ["{C1}", "{C2}", "{C3}", "{C1, C3}"], None, 2, "april - march = {C3}.", "april - march = {C3}."),
    q("Which loop gives keys and values together?", "Vòng lặp nào cho cả khóa và giá trị?",
      ["for k in d:", "for k, v in d.items():", "for v in d.values():", "for k, v in d:"], None, 1,
      ".items() yields (key, value) pairs.", ".items() trả về các cặp (khóa, giá trị)."),
    q("`counts[item] = 1` inside the counting loop gives:", "`counts[item] = 1` trong vòng lặp đếm cho kết quả:",
      ["correct counts", "every count equals 1", "a KeyError", "doubled counts"], ["số đếm đúng", "mọi số đếm bằng 1", "lỗi KeyError", "số đếm gấp đôi"], 1,
      "It overwrites instead of adding 1.", "Nó ghi đè thay vì cộng thêm 1."),
], ROOT)

write_quiz("pyb-functions", 1, "Functions", "Hàm", [
    q("In `def bonus(sales, rate=0.02):`, `rate` is:", "Trong `def bonus(sales, rate=0.02):`, `rate` là:",
      ["required", "optional with a default", "a global variable", "a keyword"], ["bắt buộc", "tùy chọn, có giá trị mặc định", "biến toàn cục", "từ khóa"], 1,
      "A parameter with `=` has a default and may be omitted.", "Tham số có `=` có giá trị mặc định và có thể bỏ qua."),
    q("What does `f()` return?\n```\ndef f():\n    for x in [1, 2, 3]:\n        return x\n```", "`f()` trả về gì?\n```\ndef f():\n    for x in [1, 2, 3]:\n        return x\n```",
      ["1", "3", "[1, 2, 3]", "6"], None, 0, "return ends the function at the first item.", "return kết thúc hàm ngay ở phần tử đầu tiên."),
    q("A variable created inside a function is:", "Biến tạo bên trong hàm là:", ["global", "local", "constant", "shared"],
      ["toàn cục", "cục bộ", "hằng số", "dùng chung"], 1, "It exists only while the function runs.", "Nó chỉ tồn tại khi hàm đang chạy."),
    q("`def f(a, b=2)` called as `f(1, b=5)`: b is", "`def f(a, b=2)` gọi bằng `f(1, b=5)`: b là", ["2", "5", "1", "an error"], None, 1,
      "The keyword argument overrides the default.", "Đối số theo tên ghi đè giá trị mặc định."),
    q("Why split a payout calculation into `tiered_commission` and `kpi_bonus`?", "Vì sao tách phép tính thu nhập thành `tiered_commission` và `kpi_bonus`?",
      ["It runs faster", "Each part can be checked and reused separately", "Python requires it", "To avoid return"],
      ["Chạy nhanh hơn", "Mỗi phần kiểm tra và dùng lại được riêng", "Python bắt buộc", "Để tránh return"], 1,
      "Small named functions are easy to test, read and reuse.", "Hàm nhỏ có tên rõ ràng dễ kiểm thử, dễ đọc và dùng lại."),
])

write_quiz("pyb-functions", 2, "Practice: write helpers", "Luyện tập: viết hàm phụ", [
    order("Order the lines of `attainment(actual, target)` (None when the target is 0).",
          "Sắp xếp các dòng của `attainment(actual, target)` (None khi target bằng 0).",
          ["def attainment(actual, target):", "    if target == 0:", "        return None", "    return round(actual / target, 3)"],
          "Guard clause first, then the normal case.", "Xử lý trường hợp đặc biệt trước, rồi đến trường hợp thường.", code=True),
    order("Order the lines that compute the team total correctly.", "Sắp xếp các dòng tính đúng tổng doanh số của nhóm.",
          ["def team_sales(reps):", "    total = 0", "    for r in reps:", "        total += r[\"actual\"]", "    return total"],
          "return is after the loop, at the same indentation as for.", "return đặt sau vòng lặp, cùng thụt lề với for.", code=True),
    q("Progressive commission (3% to 50M, 5% from 50M to 100M) on 80,000,000 đ is", "Hoa hồng lũy tiến (3% đến 50 triệu, 5% từ 50 đến 100 triệu) trên 80.000.000 đ là",
      ["2,400,000", "3,000,000", "4,000,000", "1,500,000"], None, 1,
      "50M × 3% = 1.5M plus 30M × 5% = 1.5M: 3,000,000 đ.", "50 triệu × 3% = 1,5 triệu cộng 30 triệu × 5% = 1,5 triệu: 3.000.000 đ."),
    q("`def f(x): print(x * 2)` then `y = f(3)`. y is", "`def f(x): print(x * 2)` rồi `y = f(3)`. y là", ["6", "'6'", "None", "3"], None, 2,
      "The function prints 6 but returns None.", "Hàm in ra 6 nhưng trả về None."),
    q("`sorted(rows, key=lambda x: (-x[1], x[0]))` sorts by", "`sorted(rows, key=lambda x: (-x[1], x[0]))` sắp theo",
      ["x[1] ascending", "x[1] descending, then x[0] ascending", "x[0] descending", "x[0] then x[1]"],
      ["x[1] tăng dần", "x[1] giảm dần, rồi x[0] tăng dần", "x[0] giảm dần", "x[0] rồi x[1]"], 1,
      "The minus sign reverses the first criterion only.", "Dấu trừ chỉ đảo chiều tiêu chí đầu tiên."),
], ROOT)

write_quiz("pyb-case-orders", 1, "Working with order records", "Làm việc với bản ghi đơn hàng", [
    q("`'2026-03-15'[:7]` is:", "`'2026-03-15'[:7]` là:", ["'2026-03'", "'2026-03-'", "'03-15'", "'2026'"], None, 0,
      "The first 7 characters: year and month.", "7 ký tự đầu: năm và tháng."),
    q("Return rate = returned orders divided by:", "Tỷ lệ trả hàng = số đơn trả hàng chia cho:",
      ["completed orders", "all orders", "cancelled orders", "customers"], ["số đơn hoàn thành", "tổng số đơn", "số đơn hủy", "số khách"], 1,
      "The rate is measured over every order placed.", "Tỷ lệ được đo trên mọi đơn đã đặt."),
    q("`int('n/a')` raises:", "`int('n/a')` gây lỗi:", ["TypeError", "ValueError", "KeyError", "nothing"], None, 1,
      "The text cannot be read as a number: ValueError (int(None) gives TypeError).", "Chuỗi không đọc được thành số: ValueError (int(None) cho TypeError)."),
    q("Why clean `status` with `.strip().lower()` before filtering?", "Vì sao làm sạch `status` bằng `.strip().lower()` trước khi lọc?",
      ["To make the code faster", "Hand-typed values vary in case and spaces", "Python requires lower case", "To sort the orders"],
      ["Để code chạy nhanh hơn", "Giá trị nhập tay khác nhau về hoa thường và khoảng trắng", "Python bắt buộc chữ thường", "Để sắp xếp đơn"], 1,
      "'Completed ' and 'completed' must count as the same status.", "'Completed ' và 'completed' phải được tính là cùng một trạng thái."),
    q("ISO date strings like '2026-03' sort:", "Chuỗi ngày ISO như '2026-03' được sắp:",
      ["randomly", "in chronological order", "by day only", "only after conversion"], ["ngẫu nhiên", "đúng thứ tự thời gian", "chỉ theo ngày", "chỉ sau khi chuyển kiểu"], 1,
      "Year, then month, with leading zeros: text order = time order.", "Năm rồi tháng, có số 0 đứng đầu: thứ tự chữ = thứ tự thời gian."),
])

write_quiz("pyb-case-orders", 2, "Practice: case steps", "Luyện tập: các bước giải case", [
    order("Put the steps of a case analysis in order.", "Sắp xếp các bước giải một câu hỏi case.",
          ["Define every metric (what counts, which denominator)", "Clean the fields used to filter and group", "Filter the rows that count",
           "Accumulate totals and counts", "Divide, round, sort, pick the top", "Check the result on the example"],
          "Definition → clean → filter → accumulate → finish → check.", "Định nghĩa → làm sạch → lọc → tích lũy → hoàn thiện → kiểm tra.",
          items_vi=["Định nghĩa từng chỉ số (tính gì, mẫu số nào)", "Làm sạch các trường dùng để lọc và gom nhóm", "Lọc các dòng được tính",
                    "Cộng dồn tổng và số đếm", "Chia, làm tròn, sắp xếp, chọn phần tử đứng đầu", "Kiểm tra kết quả trên ví dụ"]),
    order("Order the lines that sum revenue while skipping bad prices.", "Sắp xếp các dòng cộng doanh thu và bỏ qua giá lỗi.",
          ["def safe_total(orders):", "    total, bad = 0, 0", "    for o in orders:", "        try:", "            price = int(o[\"price\"])",
           "        except (ValueError, TypeError):", "            bad += 1", "            continue", "        total += o[\"qty\"] * price",
           "    return (total, bad)"],
          "Only the conversion is inside try; bad rows are counted and skipped.", "Chỉ phép chuyển kiểu nằm trong try; dòng lỗi được đếm và bỏ qua.", code=True),
    q("AOV = revenue / ?", "AOV = doanh thu / ?", ["number of completed orders", "number of items", "number of customers", "all orders"],
      ["số đơn hoàn thành", "số món", "số khách", "tổng số đơn"], 0,
      "Average order value is revenue per completed order.", "Giá trị đơn trung bình là doanh thu trên mỗi đơn hoàn thành."),
    q("Two products tie on revenue. With `key=lambda kv: (-kv[1], kv[0])` the first is", "Hai sản phẩm bằng doanh thu. Với `key=lambda kv: (-kv[1], kv[0])` sản phẩm đứng trước là",
      ["the one seen first in the data", "the one whose name comes first A→Z", "random", "the one with more orders"],
      ["sản phẩm xuất hiện trước trong dữ liệu", "sản phẩm có tên đứng trước theo A→Z", "ngẫu nhiên", "sản phẩm có nhiều đơn hơn"], 1,
      "The second element of the key breaks the tie by name.", "Phần tử thứ hai của khóa phân định theo tên."),
    q("Which line normalises cities ' hcm', 'HCM ', 'Hcm' to one value?", "Dòng nào chuẩn hóa ' hcm', 'HCM ', 'Hcm' về một giá trị?",
      ["c.upper()", "c.strip()", "c.strip().upper()", "c.title()"], None, 2,
      "Remove the spaces and unify the case.", "Bỏ khoảng trắng và thống nhất chữ hoa."),
], ROOT)

print("pyb quizzes written")
