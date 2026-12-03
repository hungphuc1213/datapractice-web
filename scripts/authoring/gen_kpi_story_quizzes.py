# scripts/authoring/gen_kpi_story_quizzes.py
"""Data Storytelling (story-*) quizzes: 2 per topic (concepts, practice cases). KPI quizzes: gen_kpi_quizzes.py.
Classification / matching exercises of the course plan are written as multiple choice; ordering exercises
(kpi-301 seven steps, story-404 storyboard...) are drag-and-drop order questions.

Run: python scripts/authoring/gen_kpi_story_quizzes.py [problems_root]
"""

from __future__ import annotations

import sys
from pathlib import Path

import theory_quiz_lib
from theory_quiz_lib import order, write_quiz

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if ROOT is not None:
    theory_quiz_lib.ROOT = ROOT

MKO = ["Metric", "KPI", "OKR (objective + key results)"]
MKO_VI = ["Metric", "KPI", "OKR (objective + key results)"]
LL = ["Leading", "Lagging"]
SMART = ["Specific", "Measurable", "Achievable", "Relevant", "Time-bound"]
AARRR = ["Acquisition", "Activation", "Retention", "Revenue", "Referral"]
SCQA = ["Situation", "Complication", "Question", "Answer"]


def q(p: str, pv: str, opts: list, opts_vi: list | None, ans: int, ex: str, exv: str) -> tuple:
    """Multiple choice; an empty explanation falls back to restating the correct option."""
    if not ex:
        ex = f"The correct answer is: {opts[ans]}."
    if not exv:
        exv = f"Đáp án đúng: {(opts_vi or opts)[ans]}."
    return (p, pv, opts, opts_vi, ans, ex, exv)


# KPI Metrics quizzes moved to gen_kpi_quizzes.py (rewritten 2026-12-01).

# ================================================================ STORY T1
write_quiz("story-what-is-storytelling", 1, "What is data storytelling", "Data storytelling là gì", [
    q("The three ingredients of data storytelling:", "Ba thành phần của data storytelling:", ["Data, narrative, visuals", "SQL, Python, Excel", "Charts, colours, fonts", "Facts, numbers, tables"],
      ["Data, narrative, visuals", "SQL, Python, Excel", "Biểu đồ, màu sắc, phông chữ", "Fact, con số, bảng"], 0, "", ""),
    q("Data + visuals without narrative tends to:", "Data + visuals mà không có narrative thường:", ["Drive change", "Enlighten but leave the meaning to the audience", "Mislead always", "Be unreadable"],
      ["Tạo ra thay đổi", "Giúp khai sáng nhưng để người xem tự hiểu ý nghĩa", "Luôn gây hiểu lầm", "Không đọc được"], 1, "Narrative supplies the 'so what'.", "Narrative mang lại phần 'so what'."),
    q("Which is an insight, not just a fact?", "Câu nào là insight, không chỉ là fact?",
      ["Mobile conversion is 1.7%.", "Mobile converts at a third of desktop because checkout needs 7 steps, so mobile growth is not becoming revenue.", "We had 12,000 sessions.", "June had 30 days."],
      ["Conversion mobile là 1,7%.", "Mobile chỉ chuyển đổi bằng một phần ba desktop vì thanh toán cần 7 bước, nên tăng trưởng mobile không thành doanh thu.", "Có 12.000 phiên.", "Tháng 6 có 30 ngày."], 1,
      "It connects facts, explains and implies a consequence.", "Nó kết nối fact, giải thích và hàm ý hệ quả."),
    q("When should you NOT build a story?", "Khi nào KHÔNG nên kể chuyện?", ["Asking for budget", "A colleague asks for yesterday's order count in chat", "Proposing a product change", "Explaining a churn spike to the CEO"],
      ["Xin ngân sách", "Đồng nghiệp hỏi số đơn hôm qua qua chat", "Đề xuất thay đổi sản phẩm", "Giải thích churn tăng với CEO"], 1, "A quick lookup needs the number, not drama.", "Tra cứu nhanh cần con số, không cần kịch tính."),
    q("Storytelling is:", "Storytelling là:", ["Pure art", "Pure science", "Both: correct data plus choices of order and words", "Decoration"],
      ["Thuần nghệ thuật", "Thuần khoa học", "Cả hai: dữ liệu đúng cộng với lựa chọn thứ tự và câu chữ", "Trang trí"], 2, "", ""),
], ROOT)

write_quiz("story-what-is-storytelling", 2, "Practice: fact or insight", "Luyện tập: fact hay insight", [
    q("\"Revenue in June: 4.2B.\"", "\"Doanh thu tháng 6: 4,2 tỷ.\"", ["Fact", "Insight"], None, 0, "A description without meaning.", "Mô tả, chưa có ý nghĩa."),
    q("\"June revenue rose 12% because the new loyalty tier made members buy twice as often; extending it to all cities could add 2B a quarter.\"",
      "\"Doanh thu tháng 6 tăng 12% vì hạng thành viên mới khiến hội viên mua thường xuyên gấp đôi; mở rộng ra mọi thành phố có thể thêm 2 tỷ mỗi quý.\"", ["Fact", "Insight"], None, 1,
      "Reason + consequence + action.", "Lý do + hệ quả + hành động."),
    q("A report has 20 charts and no conclusions. What is missing?", "Một báo cáo có 20 biểu đồ và không có kết luận. Thiếu gì?", ["Data", "Narrative", "Visuals", "Nothing"], None, 1,
      "The meaning is left to the reader.", "Ý nghĩa bị bỏ lại cho người đọc."),
    q("A memo full of strong opinions with no numbers is missing:", "Một memo đầy ý kiến mạnh mẽ nhưng không có con số thiếu:", ["Data", "Narrative", "Visuals", "Nothing"], None, 0, "", ""),
    q("A regulatory report to the central bank should mainly be:", "Báo cáo theo quy định gửi ngân hàng nhà nước chủ yếu cần:", ["Dramatic", "Accurate, complete and in the required format", "Short and funny", "Story-driven"],
      ["Kịch tính", "Chính xác, đầy đủ, đúng định dạng yêu cầu", "Ngắn và hài hước", "Dẫn dắt bằng câu chuyện"], 1, "", ""),
], ROOT)

# ================================================================ STORY T2
write_quiz("story-audience-big-idea", 1, "Audience & big idea", "Audience & big idea", [
    q("A CEO mostly cares about:", "CEO chủ yếu quan tâm:", ["SQL query details", "Revenue, risk and strategic options", "Chart fonts", "Column names"],
      ["Chi tiết câu SQL", "Doanh thu, rủi ro và lựa chọn chiến lược", "Phông chữ biểu đồ", "Tên cột"], 1, "", ""),
    q("A big idea must:", "Big idea phải:", ["Be a topic like \"Q2 retention\"", "State a point of view and what is at stake, in one complete sentence", "Contain 5 numbers", "Be a question"],
      ["Là chủ đề như \"Retention Q2\"", "Nêu quan điểm và điều bị đe dọa, trong một câu hoàn chỉnh", "Chứa 5 con số", "Là một câu hỏi"], 1, "", ""),
    q("\"D7 retention 22%\" in business language:", "\"Retention D7 22%\" bằng ngôn ngữ kinh doanh:",
      ["Retention is 22", "About 1 in 5 new users still uses the app a week later", "22 users stayed", "D7 is low"],
      ["Retention là 22", "Cứ 5 người dùng mới thì khoảng 1 người vẫn dùng app sau một tuần", "22 người ở lại", "D7 thấp"], 1, "", ""),
    q("The one-minute story contains:", "One-minute story gồm:", ["All the charts", "Context, the key finding with one number, the recommendation", "The methodology", "Only questions"],
      ["Mọi biểu đồ", "Bối cảnh, phát hiện chính kèm một con số, đề xuất", "Phương pháp luận", "Chỉ các câu hỏi"], 1, "", ""),
    q("Who should you present options to?", "Nên trình bày các lựa chọn cho ai?", ["Anyone available", "The person who can decide", "Only analysts", "Nobody"], ["Bất kỳ ai rảnh", "Người có quyền quyết định", "Chỉ analyst", "Không ai"], 1, "", ""),
], ROOT)

write_quiz("story-audience-big-idea", 2, "Practice: match and write", "Luyện tập: ghép cặp và viết", [
    q("The marketing lead needs:", "Trưởng marketing cần:", ["Server logs", "Performance by channel and where to move budget", "Payroll", "Table schemas"],
      ["Log máy chủ", "Hiệu quả theo kênh và nên chuyển ngân sách đi đâu", "Bảng lương", "Schema của bảng"], 1, "", ""),
    q("The engineer on call needs:", "Kỹ sư trực cần:", ["Brand strategy", "What broke, when, on which version, how to reproduce", "Quarterly OKRs", "A slogan"],
      ["Chiến lược thương hiệu", "Cái gì hỏng, khi nào, ở phiên bản nào, cách tái hiện", "OKR quý", "Một slogan"], 1, "", ""),
    q("Which big idea meets all three criteria?", "Big idea nào đạt cả ba tiêu chí?",
      ["Register and DAU analysis", "DAU is interesting", "Registrations beat the KPI but DAU is 15% below, so we are buying users who do not stay: shift budget to activation.", "What about DAU?"],
      ["Phân tích Register và DAU", "DAU rất thú vị", "Lượt đăng ký vượt KPI nhưng DAU thấp hơn 15%, nghĩa là ta đang mua người dùng không ở lại: chuyển ngân sách sang activation.", "Còn DAU thì sao?"], 2, "", ""),
    q("\"p < 0.05\" for a manager:", "\"p < 0,05\" cho sếp:", ["Statistically significant at alpha 5%", "The difference is very unlikely to be chance", "p is small", "The test passed"],
      ["Có ý nghĩa thống kê ở alpha 5%", "Khác biệt này rất khó là do ngẫu nhiên", "p nhỏ", "Kiểm định đã qua"], 1, "", ""),
    q("You cannot write your big idea yet. You should:", "Bạn chưa viết được big idea. Bạn nên:", ["Start the slides anyway", "Go back to the analysis until the message is clear", "Copy last month's", "Ask the audience to decide"],
      ["Cứ làm slide", "Quay lại phân tích đến khi thông điệp rõ ràng", "Chép của tháng trước", "Nhờ người nghe tự quyết"], 1, "", ""),
], ROOT)

# ================================================================ STORY T3
write_quiz("story-structure", 1, "Story structure", "Cấu trúc câu chuyện", [
    q("The end of a story should:", "Phần kết của câu chuyện nên:", ["Say \"Questions?\"", "Answer the opening question and call for a specific action", "Show the raw data", "Introduce a new topic"],
      ["Nói \"Có câu hỏi nào không?\"", "Trả lời câu hỏi mở đầu và kêu gọi hành động cụ thể", "Hiện dữ liệu thô", "Mở ra chủ đề mới"], 1, "", ""),
    q("\"Since the new release, Android success rate fell from 98% to 94%\" is the:", "\"Từ bản cập nhật mới, success rate Android giảm từ 98% xuống 94%\" là phần:", SCQA, None, 1,
      "What changed.", "Điều đã thay đổi."),
    q("The Pyramid Principle starts with:", "Pyramid Principle bắt đầu bằng:", ["The data", "The answer", "The methodology", "A joke"], ["Dữ liệu", "Câu trả lời", "Phương pháp", "Một câu đùa"], 1, "", ""),
    q("Supporting arguments in a pyramid group should be:", "Các lập luận hỗ trợ trong một nhóm của pyramid nên:", ["As many as possible", "Of the same kind and MECE, usually about 3", "Random", "Only numbers"],
      ["Càng nhiều càng tốt", "Cùng loại và MECE, thường khoảng 3", "Ngẫu nhiên", "Chỉ là con số"], 1, "", ""),
    q("\"ZipPay processes 2 million payments a day\" is the:", "\"ZipPay xử lý 2 triệu giao dịch mỗi ngày\" là phần:", SCQA, None, 0, "Shared context.", "Bối cảnh chung."),
], ROOT)

write_quiz("story-structure", 2, "Practice: build the structure", "Luyện tập: dựng cấu trúc", [
    order("Order the SCQA opening.", "Sắp xếp đoạn mở đầu SCQA.",
          ["Bếp Nhà has 120 stores and grew 8% a year.", "This quarter, same-store sales fell 5% in the South.", "What is driving the decline, and what should we do?",
           "A new competitor's delivery app took our weekday customers; matching free delivery in 3 districts is the fastest fix."],
          "Situation → Complication → Question → Answer.", "Situation → Complication → Question → Answer.",
          items_vi=["Bếp Nhà có 120 cửa hàng và tăng trưởng 8% mỗi năm.", "Quý này, doanh số cùng cửa hàng ở miền Nam giảm 5%.", "Điều gì gây ra mức giảm, và ta nên làm gì?",
                    "App giao hàng của đối thủ mới đã lấy khách ngày thường của ta; miễn phí giao hàng ở 3 quận là cách khắc phục nhanh nhất."]),
    q("\"What caused it, and how fast can we fix it?\" is the:", "\"Nguyên nhân là gì, và sửa nhanh được đến đâu?\" là phần:", SCQA, None, 2, "", ""),
    q("In a pyramid, which is the governing thought?", "Trong pyramid, đâu là ý chủ đạo?",
      ["Android success rate fell 4 points", "We should roll back the bank SDK today", "Timeouts doubled", "Tickets rose 30%"],
      ["Success rate Android giảm 4 điểm", "Ta nên rollback SDK ngân hàng ngay hôm nay", "Timeout tăng gấp đôi", "Ticket tăng 30%"], 1, "The others support it.", "Các ý còn lại hỗ trợ nó."),
    q("Which paragraph belongs in the middle?", "Đoạn nào thuộc phần thân bài?",
      ["Our goal this quarter is growth.", "Timeouts rose from 0.5% to 4% only on SDK 3.2, matching the drop day by day.", "Approve the rollback today.", "Thank you."],
      ["Mục tiêu quý này là tăng trưởng.", "Timeout tăng từ 0,5% lên 4% chỉ ở SDK 3.2, khớp với mức giảm từng ngày.", "Hãy duyệt rollback hôm nay.", "Cảm ơn."], 1, "Evidence.", "Bằng chứng."),
    q("The best final slide:", "Slide cuối tốt nhất:", ["\"Questions?\"", "\"Approve the rollback today; payments team reports Friday. Expected: success rate back to 97%.\"", "A thank-you photo", "The full dataset"],
      ["\"Có câu hỏi nào không?\"", "\"Duyệt rollback hôm nay; team thanh toán báo cáo thứ Sáu. Kỳ vọng: success rate về 97%.\"", "Ảnh cảm ơn", "Toàn bộ dữ liệu"], 1, "", ""),
], ROOT)

# ================================================================ STORY T4
write_quiz("story-narrative-techniques", 1, "Narrative flow", "Mạch kể", [
    q("For a busy executive, the usual best flow is:", "Với lãnh đạo bận rộn, mạch kể thường tốt nhất là:", ["Chronological", "Lead with the ending", "Alphabetical", "Random"],
      ["Theo trình tự thời gian", "Lead with the ending", "Theo chữ cái", "Ngẫu nhiên"], 1, "", ""),
    q("Horizontal logic means:", "Horizontal logic nghĩa là:", ["Charts are horizontal", "The slide titles alone tell the story", "Text is left-aligned", "Slides are wide"],
      ["Biểu đồ nằm ngang", "Chỉ riêng tiêu đề các slide đã kể được câu chuyện", "Chữ căn trái", "Slide khổ rộng"], 1, "", ""),
    q("Vertical logic means:", "Vertical logic nghĩa là:", ["Everything on a slide supports its title", "Charts are vertical bars", "Slides are portrait", "Titles are long"],
      ["Mọi thứ trên slide hỗ trợ tiêu đề của nó", "Biểu đồ cột đứng", "Slide khổ dọc", "Tiêu đề dài"], 0, "", ""),
    q("Revenue up 10% while new customers fall 12% is a:", "Doanh thu tăng 10% trong khi khách mới giảm 12% là:", ["Hidden gem", "Divergence", "Outlier", "Trend"], None, 1, "", ""),
    q("Reverse storyboarding means:", "Reverse storyboarding nghĩa là:", ["Building slides from the end", "Writing all slide titles before making charts", "Reading slides backwards", "Removing the storyboard"],
      ["Làm slide từ cuối lên", "Viết tiêu đề mọi slide trước khi làm biểu đồ", "Đọc slide ngược", "Bỏ storyboard"], 1, "", ""),
], ROOT)

write_quiz("story-narrative-techniques", 2, "Practice: storyboard", "Luyện tập: storyboard", [
    order("Storyboard: order the 6 slide titles to lead with the ending.", "Storyboard: sắp 6 tiêu đề slide theo mạch lead with the ending.",
          ["Shift 20% of the push budget to onboarding to cut early churn by a third", "60% of new players quit before level 5",
           "Players from push notifications quit twice as often", "Players who finish the tutorial stay 3× longer", "A shorter tutorial test raised day-7 retention by 9 points",
           "Plan: roll out in July, review churn weekly"],
          "Recommendation first, then the evidence in a logical order, then the plan.", "Đề xuất trước, rồi bằng chứng theo thứ tự hợp lý, rồi kế hoạch.",
          items_vi=["Chuyển 20% ngân sách push sang onboarding để giảm một phần ba churn nhóm mới", "60% người chơi mới bỏ cuộc trước level 5",
                    "Người chơi đến từ push bỏ cuộc nhiều gấp đôi", "Người hoàn thành tutorial ở lại lâu gấp 3 lần", "Thử nghiệm tutorial ngắn hơn tăng retention ngày 7 thêm 9 điểm",
                    "Kế hoạch: triển khai trong tháng 7, review churn hằng tuần"]),
    q("Vũng Tàu: 6% of revenue, +43% growth vs +8% for the chain. This is a:", "Vũng Tàu: 6% doanh thu, tăng 43% so với 8% của cả chuỗi. Đây là:", ["Divergence", "Hidden gem", "Mix effect", "Seasonality"], None, 1, "", ""),
    q("Reading only the titles, the story jumps from \"Q2 sales\" to \"Thank you\". What fails?", "Chỉ đọc tiêu đề, câu chuyện nhảy từ \"Doanh số Q2\" sang \"Cảm ơn\". Điều gì không đạt?",
      ["Vertical logic", "Horizontal logic", "Colour", "Font"], None, 1, "", ""),
    q("An audit committee wants to check how you reached a number. Best flow:", "Ủy ban kiểm toán muốn kiểm tra cách bạn có được con số. Mạch kể tốt nhất:",
      ["Lead with the ending", "Chronological (method then result)", "No structure", "Only the conclusion"], ["Lead with the ending", "Theo trình tự (phương pháp rồi kết quả)", "Không cấu trúc", "Chỉ kết luận"], 1, "", ""),
    q("A slide titled \"Mobile drives the decline\" shows a chart of desktop traffic only. What fails?", "Slide có tiêu đề \"Mobile gây ra mức giảm\" chỉ hiện biểu đồ traffic desktop. Điều gì không đạt?",
      ["Horizontal logic", "Vertical logic", "Big idea", "SCQA"], None, 1, "The content does not prove the title.", "Nội dung không chứng minh tiêu đề."),
], ROOT)

# ================================================================ STORY T5
write_quiz("story-insight-to-action", 1, "From insight to recommendation", "Từ insight đến đề xuất", [
    q("Which answers \"so what?\"", "Câu nào trả lời \"so what?\"",
      ["Early churn is 60%.", "Most churn happens before players reach the fun part, so acquisition money is wasted.", "We have 3 channels.", "Level 5 exists."],
      ["Churn nhóm đầu là 60%.", "Phần lớn churn xảy ra trước khi người chơi đến phần thú vị, nên tiền thu hút bị lãng phí.", "Ta có 3 kênh.", "Có level 5."], 1, "", ""),
    q("\"Players churn because the push message over-promises\" (not yet tested) is a:", "\"Người chơi rời bỏ vì thông điệp push hứa quá mức\" (chưa kiểm chứng) là:", ["Conclusion", "Hypothesis"], ["Kết luận", "Giả thuyết"], 1,
      "Say how you would test it.", "Hãy nói cách kiểm chứng nó."),
    q("A good recommendation includes:", "Một đề xuất tốt gồm:", ["Only a direction", "Who, what, by when, measured how", "A long list of ideas", "No numbers"],
      ["Chỉ một hướng đi", "Ai, làm gì, trước khi nào, đo thế nào", "Một danh sách dài ý tưởng", "Không có con số"], 1, "", ""),
    q("Where do detailed backup tables go?", "Bảng số liệu chi tiết để ở đâu?", ["Main slides", "Appendix, ready for questions", "Nowhere", "The title"], ["Slide chính", "Phụ lục, sẵn sàng cho câu hỏi", "Không cần", "Tiêu đề"], 1, "", ""),
    q("Why exclude segments with only 2 players?", "Vì sao loại các nhóm chỉ có 2 người chơi?", ["They are boring", "Their rates are too unreliable to act on", "SQL cannot count them", "To shorten the table"],
      ["Chúng nhàm chán", "Tỷ lệ của chúng quá thiếu tin cậy để hành động", "SQL không đếm được", "Để bảng ngắn hơn"], 1, "", ""),
], ROOT)

write_quiz("story-insight-to-action", 2, "Practice: conclusions and recommendations", "Luyện tập: kết luận và đề xuất", [
    q("\"Push-acquired players churn at 60% vs 21% for banner players (n = 120 and 140).\"", "\"Người chơi từ push rời bỏ 60% so với 21% người chơi từ banner (n = 120 và 140).\"", ["Conclusion", "Hypothesis"],
      ["Kết luận", "Giả thuyết"], 0, "Supported by the data you have.", "Được dữ liệu hiện có hỗ trợ."),
    q("\"The new level design is probably too hard.\" (no data yet)", "\"Thiết kế level mới có lẽ quá khó.\" (chưa có dữ liệu)", ["Conclusion", "Hypothesis"], ["Kết luận", "Giả thuyết"], 1, "", ""),
    q("Which recommendation is specific and measurable?", "Đề xuất nào cụ thể và đo được?",
      ["Improve onboarding.", "Growth team: shorten levels 1-4 by 15 July; success = early churn below 45% by end of August.", "Think about churn.", "Be more customer-centric."],
      ["Cải thiện onboarding.", "Team Growth: rút ngắn level 1-4 trước 15/7; thành công = churn nhóm đầu dưới 45% vào cuối tháng 8.", "Suy nghĩ về churn.", "Lấy khách hàng làm trung tâm hơn."], 1, "", ""),
    q("\"Rewrite the push copy for new players\" belongs to which team?", "\"Viết lại nội dung push cho người chơi mới\" thuộc team nào?", ["Growth / CRM", "Finance", "Legal", "Data engineering"],
      ["Growth / CRM", "Tài chính", "Pháp chế", "Data engineering"], 0, "", ""),
    q("\"Fix the crash on level 3 on Android 10\" belongs to:", "\"Sửa lỗi crash ở level 3 trên Android 10\" thuộc team:", ["Marketing", "Engineering", "Finance", "HR"], ["Marketing", "Kỹ thuật", "Tài chính", "Nhân sự"], 1, "", ""),
], ROOT)

# ================================================================ STORY T6
write_quiz("story-visual-storytelling", 1, "Visual storytelling", "Visual storytelling", [
    q("To focus attention on one line in a chart with 6 lines:", "Để hướng sự chú ý vào một đường trong biểu đồ có 6 đường:", ["Use 6 bright colours", "Colour it and make the others grey", "Make it 3-D", "Add a legend"],
      ["Dùng 6 màu sáng", "Tô màu đường đó, các đường khác màu xám", "Làm 3D", "Thêm chú giải"], 1, "", ""),
    q("Which is a message title?", "Đâu là tiêu đề thông điệp?", ["Revenue by month, 2026", "Revenue recovered in June after two months of decline", "Chart 3", "Monthly data"],
      ["Doanh thu theo tháng, 2026", "Doanh thu phục hồi trong tháng 6 sau hai tháng giảm", "Biểu đồ 3", "Dữ liệu tháng"], 1, "", ""),
    q("Which element is clutter to remove first?", "Thành phần rối mắt nên bỏ trước tiên:", ["Data labels on the key point", "Heavy background grid and 3-D effect", "The title", "The axis of the key metric"],
      ["Nhãn dữ liệu ở điểm quan trọng", "Lưới nền đậm và hiệu ứng 3D", "Tiêu đề", "Trục của metric chính"], 1, "", ""),
    q("A bar chart's y-axis starts at 95 instead of 0. Effect:", "Trục y của biểu đồ cột bắt đầu từ 95 thay vì 0. Tác động:", ["More honest", "Small differences look huge", "No effect", "Easier to read"],
      ["Trung thực hơn", "Khác biệt nhỏ trông rất lớn", "Không ảnh hưởng", "Dễ đọc hơn"], 1, "", ""),
    q("Annotations are most useful to:", "Chú thích hữu ích nhất để:", ["Fill empty space", "Explain a spike or event right where it happens", "Repeat the title", "Show the data source only"],
      ["Lấp chỗ trống", "Giải thích điểm đột biến hoặc sự kiện ngay tại chỗ", "Lặp lại tiêu đề", "Chỉ ghi nguồn dữ liệu"], 1, "", ""),
], ROOT)

write_quiz("story-visual-storytelling", 2, "Practice: fix the chart story", "Luyện tập: sửa câu chuyện của biểu đồ", [
    q("Best rewrite of \"Conversion by device\":", "Cách viết lại tốt nhất cho \"Conversion theo thiết bị\":", ["Conversion (by device)", "Mobile converts at a third of desktop", "Device conversion data", "Conversion!"],
      ["Conversion (theo thiết bị)", "Mobile chỉ chuyển đổi bằng một phần ba desktop", "Dữ liệu conversion thiết bị", "Conversion!"], 1, "", ""),
    q("A chart claims \"Sales doubled!\" using only the two best weeks of the year. The problem:", "Biểu đồ khẳng định \"Doanh số tăng gấp đôi!\" chỉ dùng hai tuần tốt nhất năm. Vấn đề:",
      ["Colour", "Cherry-picked period", "Font size", "Too many labels"], ["Màu sắc", "Chọn giai đoạn có lợi", "Cỡ chữ", "Quá nhiều nhãn"], 1, "", ""),
    q("\"Satisfaction 100%!\" based on 3 survey answers. What is missing?", "\"Hài lòng 100%!\" dựa trên 3 câu trả lời khảo sát. Thiếu gì?", ["A brighter colour", "The base size (n = 3)", "A pie chart", "A logo"],
      ["Màu sáng hơn", "Cỡ mẫu (n = 3)", "Biểu đồ tròn", "Logo"], 1, "", ""),
    q("Same region shown blue on slide 2 and orange on slide 5. Fix:", "Cùng một vùng có màu xanh ở slide 2 và màu cam ở slide 5. Cách sửa:", ["Keep it", "Use one colour per segment throughout", "Use rainbow colours", "Remove colours"],
      ["Giữ nguyên", "Mỗi nhóm một màu cố định xuyên suốt", "Dùng màu cầu vồng", "Bỏ màu"], 1, "", ""),
    q("Why add direct labels instead of a legend?", "Vì sao dùng nhãn trực tiếp thay cho chú giải?", ["Legends are illegal", "Readers do not need to look back and forth", "Labels are smaller", "No reason"],
      ["Chú giải bị cấm", "Người đọc không phải nhìn qua lại", "Nhãn nhỏ hơn", "Không có lý do"], 1, "", ""),
], ROOT)

# ================================================================ STORY T7
write_quiz("story-formats-delivery", 1, "Formats & delivery", "Hình thức & trình bày", [
    q("Weekly KPI status for the team:", "Tình hình KPI hằng tuần cho team:", ["A 30-slide deck", "A short update message", "A printed book", "A video"], ["Bộ slide 30 trang", "Một tin nhắn cập nhật ngắn", "Một cuốn sách in", "Một video"], 1, "", ""),
    q("Recurring monitoring where users explore by themselves:", "Theo dõi định kỳ, người dùng tự khám phá:", ["Dashboard", "Memo", "Single chart", "Speech"], ["Dashboard", "Memo", "Một biểu đồ", "Bài phát biểu"], 0, "", ""),
    q("Complex reasoning read alone and kept as a record:", "Lập luận phức tạp để đọc riêng và lưu hồ sơ:", ["Written report / memo", "Slack emoji", "Dashboard", "Single KPI tile"],
      ["Báo cáo viết / memo", "Emoji trên Slack", "Dashboard", "Một ô KPI"], 0, "", ""),
    q("A good KPI update message follows:", "Tin nhắn cập nhật KPI tốt theo thứ tự:", ["Greeting → history → numbers", "Number → comparison → reason → next step", "Reason → greeting", "Charts only"],
      ["Chào hỏi → lịch sử → con số", "Con số → so sánh → lý do → bước tiếp theo", "Lý do → chào hỏi", "Chỉ biểu đồ"], 1, "", ""),
    q("Asked a question you cannot answer in the meeting:", "Được hỏi một câu không trả lời được trong buổi họp:", ["Guess confidently", "Admit it and promise a follow-up with a date", "Change the topic", "Blame the data team"],
      ["Đoán một cách tự tin", "Thừa nhận và hứa cập nhật kèm thời hạn", "Đổi chủ đề", "Đổ lỗi cho team dữ liệu"], 1, "", ""),
], ROOT)

write_quiz("story-formats-delivery", 2, "Practice: deliver the story", "Luyện tập: truyền tải câu chuyện", [
    order("Order the update message parts.", "Sắp xếp các phần của tin nhắn cập nhật.",
          ["Payment success 97.1%", "−0.8 pp vs last week, below the 98% target", "Bank timeout on Android since Tuesday", "Fix ships Thursday; we watch Android daily"],
          "Number → comparison → reason → next step.", "Con số → so sánh → lý do → bước tiếp theo.",
          items_vi=["Success rate thanh toán 97,1%", "−0,8 điểm % so với tuần trước, dưới target 98%", "Lỗi timeout ngân hàng trên Android từ thứ Ba", "Bản sửa phát hành thứ Năm; theo dõi Android hằng ngày"]),
    order("Order the steps to build a full story from data.", "Sắp xếp các bước xây câu chuyện hoàn chỉnh từ dữ liệu.",
          ["Write the big idea", "Choose the structure (SCQA or pyramid)", "Write 4-6 message titles", "Make one chart per title", "Add the recommendation with owners", "Put details in the appendix"],
          "Message first, structure, titles, charts, action, appendix.", "Thông điệp trước, cấu trúc, tiêu đề, biểu đồ, hành động, phụ lục.",
          items_vi=["Viết big idea", "Chọn cấu trúc (SCQA hoặc pyramid)", "Viết 4-6 tiêu đề thông điệp", "Mỗi tiêu đề một biểu đồ", "Thêm đề xuất kèm người phụ trách", "Đưa chi tiết vào phụ lục"]),
    q("A CEO asks \"Is this difference real or noise?\" The best prepared answer:", "CEO hỏi \"Khác biệt này là thật hay nhiễu?\" Câu trả lời đã chuẩn bị tốt nhất:",
      ["\"Trust me.\"", "\"It held for 6 weeks on 40k users each; a test shows it is very unlikely to be chance.\"", "\"Maybe.\"", "\"Data is always noisy.\""],
      ["\"Hãy tin tôi.\"", "\"Nó duy trì trong 6 tuần trên 40 nghìn người dùng mỗi nhóm; kiểm định cho thấy rất khó là do ngẫu nhiên.\"", "\"Có thể.\"", "\"Dữ liệu lúc nào cũng nhiễu.\""], 1, "", ""),
    q("A one-chart message in a chat should have:", "Thông điệp một biểu đồ trong chat nên có:", ["No title", "A message title and one highlighted point", "10 series", "A legend only"],
      ["Không tiêu đề", "Tiêu đề thông điệp và một điểm được làm nổi bật", "10 chuỗi dữ liệu", "Chỉ chú giải"], 1, "", ""),
    q("During a live presentation you should:", "Khi trình bày trực tiếp bạn nên:", ["Read every slide", "Open with the big idea and pause after the key chart", "Show all 40 charts", "Skip the recommendation"],
      ["Đọc từng slide", "Mở đầu bằng big idea và dừng lại sau biểu đồ quan trọng", "Chiếu cả 40 biểu đồ", "Bỏ qua đề xuất"], 1, "", ""),
], ROOT)

print("kpi + story quizzes written")
