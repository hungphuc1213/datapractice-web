# scripts/authoring/gen_ct_quizzes.py
"""Generate the Critical Thinking & Problem Solving course quizzes (2 per topic: concepts, practice cases).

Run: python scripts/authoring/gen_ct_quizzes.py
"""

from __future__ import annotations

from theory_quiz_lib import write_quiz

STEPS = ["Clarify", "Question", "Identify", "Analyse", "Evaluate", "Create"]
BIAS = ["Confirmation bias", "Survivorship bias", "Anchoring bias", "Selection bias"]
MECE = ["ME only", "CE only", "Both ME and CE", "Neither"]
MECE_VI = ["Chỉ ME", "Chỉ CE", "Cả ME và CE", "Không đạt cả hai"]
QUAD = ["Quick win", "Big bet", "Fill-in", "Money pit"]

write_quiz("ct-critical-thinking", 1, "Critical thinking basics", "Cơ bản về tư duy phản biện", [
    ("Critical thinking has two components:", "Tư duy phản biện gồm hai thành phần:",
     ["Skills and the habit of using them", "Intelligence and luck", "Tools and templates", "Speed and memory"],
     ["Kỹ năng và thói quen sử dụng chúng", "Trí thông minh và may mắn", "Công cụ và template", "Tốc độ và trí nhớ"],
     0, "A set of information-processing skills plus the habit of using them to guide behaviour.", "Một bộ kỹ năng xử lý thông tin cộng với thói quen dùng chúng để định hướng hành động."),
    ("What is the correct order of the six steps?", "Thứ tự đúng của sáu bước là gì?",
     ["Question → Clarify → Create → Identify → Analyse → Evaluate", "Clarify → Question → Identify → Analyse → Evaluate → Create", "Create → Evaluate → Analyse → Identify → Question → Clarify", "Identify → Clarify → Analyse → Question → Create → Evaluate"],
     None, 1, "Clarify, Question, Identify, Analyse, Evaluate, Create.", "Clarify, Question, Identify, Analyse, Evaluate, Create."),
    ("'What question or goal am I addressing?' belongs to which step?", "'Tôi đang trả lời câu hỏi hay mục tiêu nào?' thuộc bước nào?",
     STEPS, None, 0, "Clarify the purpose and context.", "Clarify: làm rõ mục đích và bối cảnh."),
    ("Eliminating outdated or fake sources is the goal of which step?", "Loại bỏ nguồn lỗi thời hoặc giả mạo là mục tiêu của bước nào?",
     STEPS, None, 1, "Question your sources of information.", "Question: chất vấn nguồn thông tin."),
    ("In problem solving, 'questioning claims, alternative thinking, drawing conclusions' is which critical-thinking skill?", "Trong giải quyết vấn đề, 'chất vấn luận điểm, nghĩ phương án khác, rút ra kết luận' là kỹ năng nào?",
     ["Interpretation", "Analysis", "Evaluation", "Inference"], None, 3, "Inference supports the conclusion step.", "Inference hỗ trợ bước kết luận."),
])

write_quiz("ct-critical-thinking", 2, "Practice: think before concluding", "Luyện tập: nghĩ trước khi kết luận", [
    ("Cinema revenue on one day dropped to 7M vs a usual ~60M. A colleague says the campaign failed. Your first move:", "Doanh thu rạp một ngày tụt còn 7 triệu so với ~60 triệu thường ngày. Đồng nghiệp nói chiến dịch thất bại. Việc đầu tiên của bạn:",
     ["Agree and stop the campaign", "Check what else happened that day (holiday, outage, event)", "Delete the outlier", "Average it with nearby days"],
     ["Đồng ý và dừng chiến dịch", "Kiểm tra hôm đó còn chuyện gì (lễ, sự cố, sự kiện)", "Xóa outlier", "Lấy trung bình với các ngày lân cận"],
     1, "Look for alternative explanations before concluding.", "Tìm lời giải thích khác trước khi kết luận."),
    ("Which statement is a fact rather than an interpretation?", "Phát biểu nào là sự thật thay vì diễn giải?",
     ["Customers dislike the new UI", "Orders fell 12% week over week", "The team is not motivated", "Competitors are winning"],
     ["Khách không thích UI mới", "Đơn hàng giảm 12% so với tuần trước", "Team thiếu động lực", "Đối thủ đang thắng"],
     1, "A measured observation is a fact; the rest are interpretations to test.", "Quan sát đo được là sự thật; còn lại là diễn giải cần kiểm chứng."),
    ("'Conversion is 3.1%.' The most useful critical question is:", "'Conversion là 3,1%.' Câu hỏi phản biện hữu ích nhất là:",
     ["Can we make it bold?", "Compared with what — last month, target, industry?", "Who wrote the query?", "Is 3.1 a prime number?"],
     ["Có thể in đậm không?", "So với cái gì — tháng trước, mục tiêu, ngành?", "Ai viết query?", "3,1 có phải số nguyên tố không?"],
     1, "A number without a benchmark means little.", "Con số không có mốc so sánh thì ít ý nghĩa."),
    ("A sales drop over 3 months: examining the steps of the funnel and the causes and connections is which step?", "Doanh số giảm 3 tháng: xem xét các bước của funnel và nguyên nhân, mối liên hệ là bước nào?",
     STEPS, None, 3, "Analyse = examine components and how they work together.", "Analyse = xem xét các thành phần và cách chúng tác động lẫn nhau."),
    ("Formulating your main claim, gathering evidence, structuring and refining the argument is which step?", "Phát biểu luận điểm chính, tập hợp bằng chứng, cấu trúc và tinh chỉnh lập luận là bước nào?",
     STEPS, None, 5, "Create (synthesise) your own argument in 4 steps.", "Create: tổng hợp lập luận của mình qua 4 bước."),
])

write_quiz("ct-arguments-bias", 1, "Arguments & biases", "Lập luận & bias", [
    ("'Conversion rose from 2.1% to 2.6%' is which part of an argument?", "'Conversion tăng từ 2,1% lên 2,6%' là phần nào của lập luận?",
     ["Claim", "Evidence", "Reasoning", "Recommendation"], None, 1, "Data supporting the claim is evidence.", "Dữ liệu hỗ trợ luận điểm là bằng chứng."),
    ("Studying only current loyal customers to learn why customers stay is:", "Chỉ nghiên cứu khách trung thành hiện tại để hiểu vì sao khách ở lại là:",
     BIAS, None, 1, "The churned customers (non-survivors) are missing.", "Thiếu nhóm đã rời bỏ (không sống sót)."),
    ("Forecasting 20% growth simply because last year was 20% is:", "Dự báo tăng 20% chỉ vì năm ngoái tăng 20% là:",
     BIAS, None, 2, "Over-relying on the first number heard.", "Phụ thuộc quá mức vào con số nghe đầu tiên."),
    ("Ice-cream sales and drownings rise together. The best explanation:", "Doanh số kem và số vụ đuối nước cùng tăng. Lời giải thích tốt nhất:",
     ["Ice cream causes drowning", "A third factor (hot weather) drives both", "Drowning causes ice-cream sales", "Pure coincidence, ignore it"],
     ["Kem gây đuối nước", "Một yếu tố thứ ba (thời tiết nóng) tác động cả hai", "Đuối nước làm tăng doanh số kem", "Trùng hợp, bỏ qua"],
     1, "Correlation ≠ causation: look for confounders.", "Tương quan ≠ nhân quả: tìm yếu tố gây nhiễu."),
    ("The antidote to confirmation bias is:", "Cách khắc phục confirmation bias là:",
     ["Collect more data that supports you", "Write down what result would prove you wrong, then look for it", "Ask the CEO", "Use a bigger chart"],
     ["Thu thêm dữ liệu ủng hộ mình", "Viết ra kết quả nào sẽ chứng minh mình sai, rồi đi tìm nó", "Hỏi CEO", "Dùng biểu đồ to hơn"],
     1, "Actively seek disconfirming evidence.", "Chủ động tìm bằng chứng phản bác."),
])

write_quiz("ct-arguments-bias", 2, "Practice: name the flaw", "Luyện tập: gọi tên lỗi", [
    ("'A survey of our app users shows 90% love the product, so all customers love it.' The main flaw:", "'Khảo sát người dùng app cho thấy 90% yêu sản phẩm, vậy mọi khách hàng đều yêu nó.' Lỗi chính:",
     BIAS, None, 3, "App users are not representative of all customers.", "Người dùng app không đại diện cho mọi khách hàng."),
    ("'Revenue fell right after the redesign, so the redesign caused it.' This is:", "'Doanh thu giảm ngay sau khi đổi giao diện, vậy giao diện mới là nguyên nhân.' Đây là:",
     ["Post hoc fallacy", "False dilemma", "Appeal to authority", "Sound reasoning"], ["Ngụy biện post hoc", "Song đề giả", "Viện dẫn thẩm quyền", "Lập luận vững"],
     0, "Sequence alone is not cause; check what else changed.", "Trình tự thời gian chưa phải nhân quả; kiểm tra điều gì khác đã thay đổi."),
    ("'Either we cut prices or we lose the market.' This is:", "'Hoặc giảm giá, hoặc mất thị trường.' Đây là:",
     ["Hasty generalisation", "False dilemma", "Cherry-picking", "Survivorship bias"], ["Khái quát vội vàng", "Song đề giả", "Cherry-picking", "Survivorship bias"],
     1, "It ignores other options.", "Nó bỏ qua các lựa chọn khác."),
    ("An analyst shows the trend from the lowest week to the highest week to claim strong growth. This is:", "Analyst chọn từ tuần thấp nhất đến tuần cao nhất để khẳng định tăng trưởng mạnh. Đây là:",
     ["Cherry-picking", "Anchoring", "Appeal to authority", "Closure"], None, 0, "Choosing the window that fits the story.", "Chọn khoảng thời gian hợp với câu chuyện."),
    ("To claim the new checkout caused a conversion lift, the strongest extra evidence is:", "Để khẳng định checkout mới làm conversion tăng, bằng chứng bổ sung mạnh nhất là:",
     ["The PM is confident", "An A/B test group without the change shows no lift", "Conversion is higher than ever", "Users said it looks nice"],
     ["PM rất tự tin", "Nhóm A/B không có thay đổi không thấy tăng", "Conversion cao nhất từ trước tới nay", "Người dùng nói trông đẹp"],
     1, "A comparison group rules out other causes.", "Nhóm đối chứng loại trừ các nguyên nhân khác."),
])

write_quiz("ct-define-problem", 1, "Defining the problem", "Định nghĩa vấn đề", [
    ("A problem is best expressed as:", "Vấn đề được diễn đạt tốt nhất là:",
     ["A solution we want to build", "A gap between expectation and reality, ideally quantified", "A department name", "A dashboard request"],
     ["Một giải pháp ta muốn làm", "Khoảng cách giữa kỳ vọng và thực tế, tốt nhất có lượng hóa", "Tên một phòng ban", "Một yêu cầu làm dashboard"],
     1, "Quantifying the gap makes it measurable.", "Lượng hóa khoảng cách giúp đo được."),
    ("Which is the best problem statement?", "Đâu là problem statement tốt nhất?",
     ["Improve the app.", "We need more vouchers to fix retention.", "30-day repeat rate of new TikTok customers fell from 28% to 21% since August; find the main drivers before the year-end campaign.", "Retention is bad."],
     ["Cải thiện app.", "Cần thêm voucher để cải thiện retention.", "Tỷ lệ mua lại 30 ngày của khách mới từ TikTok giảm từ 28% xuống 21% từ tháng 8; tìm nguyên nhân chính trước chiến dịch cuối năm.", "Retention đang tệ."],
     2, "Specific, measurable, scoped and solution-free.", "Cụ thể, đo được, có phạm vi và không chứa giải pháp."),
    ("'Since early August' answers which of 5W1H?", "'Từ đầu tháng 8' trả lời câu nào trong 5W1H?",
     ["What", "Who", "Where", "When"], None, 3, "Timing is When.", "Thời điểm là When."),
    ("A good analysis question is:", "Một câu hỏi phân tích tốt là:",
     ["Interesting, answerable, actionable", "Long, technical, open-ended", "Fast, cheap, easy", "Visual, colourful, short"],
     ["Đáng quan tâm, trả lời được, hành động được", "Dài, kỹ thuật, mở", "Nhanh, rẻ, dễ", "Trực quan, nhiều màu, ngắn"], 0, "The three criteria.", "Ba tiêu chí."),
    ("Why define scope (in / out)?", "Vì sao cần xác định phạm vi (trong / ngoài)?",
     ["To make the analysis finishable and focused", "To avoid using SQL", "To make the deck longer", "It is optional decoration"],
     ["Để phân tích có thể hoàn thành và tập trung", "Để tránh dùng SQL", "Để deck dài hơn", "Chỉ là trang trí"], 0, "Scope keeps the work finishable.", "Phạm vi giúp công việc hoàn thành được."),
])

write_quiz("ct-define-problem", 2, "Practice: sharpen the question", "Luyện tập: làm sắc câu hỏi", [
    ("A manager says 'Sales are bad, look into it.' Your first clarifying question:", "Quản lý nói 'Doanh số tệ, xem thử đi.' Câu hỏi làm rõ đầu tiên của bạn:",
     ["Which chart type do you like?", "Bad compared with what — target, last year? Which products/regions, since when?", "Can I use Python?", "How many slides?"],
     ["Anh thích loại biểu đồ nào?", "Tệ so với cái gì — mục tiêu, năm ngoái? Sản phẩm/khu vực nào, từ khi nào?", "Em dùng Python được không?", "Bao nhiêu slide?"],
     1, "Establish the gap, scope and timing.", "Xác định khoảng cách, phạm vi và thời điểm."),
    ("'What is the meaning of our brand?' fails which criterion?", "'Ý nghĩa thương hiệu của chúng ta là gì?' không đạt tiêu chí nào?",
     ["Interesting", "Answerable", "Actionable only", "None"], ["Đáng quan tâm", "Trả lời được", "Chỉ hành động được", "Không tiêu chí nào"],
     1, "No data can answer it in a measurable way.", "Không dữ liệu nào trả lời được một cách đo lường."),
    ("Target 1,000 sign-ups/day, actual 650/day. The gap is:", "Mục tiêu 1.000 đăng ký/ngày, thực tế 650/ngày. Khoảng cách là:",
     ["−35%", "−65%", "+35%", "−53.8%"], None, 0, "(650 − 1000) / 1000 = −35%.", "(650 − 1000) / 1000 = −35%."),
    ("'Customers acquired via TikTok ads' answers which W?", "'Khách hàng đến từ quảng cáo TikTok' trả lời W nào?",
     ["What", "Who", "Where", "Why"], None, 1, "The affected group is Who.", "Nhóm bị ảnh hưởng là Who."),
    ("Which question is most actionable for a marketing budget decision?", "Câu hỏi nào hành động được nhất cho quyết định ngân sách marketing?",
     ["How many users opened the app yesterday?", "Which channel brings customers with the highest 90-day value per đồng spent?", "Do people like our logo?", "What is the history of our company?"],
     ["Hôm qua bao nhiêu người mở app?", "Kênh nào mang lại khách có giá trị 90 ngày cao nhất trên mỗi đồng chi?", "Mọi người có thích logo không?", "Lịch sử công ty là gì?"],
     1, "Its answer directly reallocates budget.", "Câu trả lời trực tiếp giúp phân bổ lại ngân sách."),
])

write_quiz("ct-root-cause", 1, "Root-cause tools", "Công cụ tìm nguyên nhân gốc", [
    ("'The dashboard is missing yesterday's data' is a:", "'Dashboard thiếu dữ liệu ngày hôm qua' là:",
     ["Root cause", "Symptom", "Solution", "Hypothesis tree"], ["Nguyên nhân gốc", "Triệu chứng", "Giải pháp", "Cây giả thuyết"], 1,
     "It is what you observe, not why it happens.", "Đó là điều quan sát được, không phải lý do."),
    ("5WHY stops when:", "5WHY dừng khi:",
     ["You have asked exactly five times", "You reach a cause you can control and fix with a process change", "Someone gets annoyed", "You find a person to blame"],
     ["Đã hỏi đúng năm lần", "Gặp nguyên nhân có thể kiểm soát và sửa bằng thay đổi quy trình", "Có người bực mình", "Tìm được người để đổ lỗi"],
     1, "Five is a guide, not a rule.", "Năm lần là gợi ý, không phải quy tắc."),
    ("The 6M of a fishbone diagram include:", "6M của biểu đồ xương cá gồm:",
     ["Man, Machine, Method, Material, Measurement, Mother nature", "Market, Money, Media, Mobile, Margin, Model", "Monday to Saturday", "Six managers"],
     ["Man, Machine, Method, Material, Measurement, Mother nature", "Market, Money, Media, Mobile, Margin, Model", "Thứ Hai đến thứ Bảy", "Sáu người quản lý"], 0,
     "People, machines, methods, materials, measurement, environment.", "Con người, máy móc, phương pháp, vật tư, đo lường, môi trường."),
    ("Pareto analysis tells you:", "Phân tích Pareto cho biết:",
     ["Why a cause happens", "Where to focus: the vital few causes behind most of the effect", "The exact solution", "The sample size"],
     ["Vì sao nguyên nhân xảy ra", "Tập trung vào đâu: số ít nguyên nhân gây ra phần lớn hệ quả", "Giải pháp chính xác", "Cỡ mẫu"], 1,
     "Pareto ranks; 5WHY/fishbone explain.", "Pareto xếp hạng; 5WHY/xương cá giải thích."),
    ("'Delivery time measured from shipping, not from order' belongs to which bone?", "'Thời gian giao tính từ lúc xuất kho, không phải từ lúc đặt' thuộc xương nào?",
     ["Man", "Machine", "Method", "Measurement"], None, 3, "How it is measured → Measurement.", "Cách đo → Measurement."),
])

write_quiz("ct-root-cause", 2, "Practice: dig deeper", "Luyện tập: đào sâu", [
    ("Customers complain about a cashier. 5WHY ends at 'not trained; probation review skipped'. Best solution:", "Khách phàn nàn về thu ngân. 5WHY dừng ở 'chưa được đào tạo; bỏ qua đánh giá thử việc'. Giải pháp tốt nhất:",
     ["Replace the cashier", "Review the training programme and tighten probation assessment", "Install cameras", "Give a discount"],
     ["Thay thu ngân", "Rà soát chương trình đào tạo và siết đánh giá thử việc", "Lắp camera", "Giảm giá cho khách"],
     1, "Fix the cause, or the next cashier repeats it.", "Sửa nguyên nhân, nếu không người sau sẽ lặp lại."),
    ("Dashboard missing data → table not updated → raw data not updated → pipeline broke → ? The next 'why' answer most likely is:", "Dashboard thiếu dữ liệu → bảng chưa cập nhật → raw chưa cập nhật → pipeline lỗi → ? Câu trả lời 'tại sao' tiếp theo hợp lý nhất:",
     ["The dashboard colours are wrong", "A platform incident with no alerting/retry", "Users opened it too early", "The CEO asked for it"],
     ["Màu dashboard sai", "Sự cố nền tảng mà không có cảnh báo/chạy lại", "Người dùng mở quá sớm", "CEO yêu cầu"],
     1, "It continues the causal chain to something fixable.", "Nó tiếp nối chuỗi nhân quả đến thứ sửa được."),
    ("Complaints: late 45%, wrong item 25%, damaged 12%, other 18%. Pareto suggests:", "Phàn nàn: trễ 45%, sai hàng 25%, hư hỏng 12%, khác 18%. Pareto gợi ý:",
     ["Fix all four equally", "Focus on late delivery and wrong item first (70%)", "Start with 'other'", "Ignore complaints"],
     ["Sửa cả bốn như nhau", "Tập trung giao trễ và sai hàng trước (70%)", "Bắt đầu với 'khác'", "Bỏ qua phàn nàn"],
     1, "The top two explain 70% of complaints.", "Hai lý do đầu chiếm 70% phàn nàn."),
    ("'Not enough drivers on weekends' goes on which fishbone bone?", "'Thiếu tài xế cuối tuần' thuộc xương nào?",
     ["Man", "Machine", "Material", "Mother nature"], None, 0, "People → Man.", "Con người → Man."),
    ("Which approach treats only the symptom?", "Cách nào chỉ xử lý triệu chứng?",
     ["Adding pipeline alerts and retries", "Manually refreshing the dashboard every morning", "Fixing the job's dependency", "Monitoring data freshness"],
     ["Thêm cảnh báo và chạy lại cho pipeline", "Refresh tay dashboard mỗi sáng", "Sửa phụ thuộc của job", "Theo dõi độ tươi dữ liệu"],
     1, "Manual refresh hides the problem until tomorrow.", "Refresh tay chỉ che vấn đề đến hôm sau."),
])

write_quiz("ct-mece-hypothesis", 1, "MECE & hypotheses", "MECE & giả thuyết", [
    ("ME means:", "ME nghĩa là:",
     ["No gaps", "No overlap between parts", "Many examples", "Most expensive"], ["Không bỏ sót", "Các phần không chồng lấn", "Nhiều ví dụ", "Đắt nhất"], 1,
     "Mutually exclusive = no overlap.", "Mutually exclusive = không chồng lấn."),
    ("Split 'Online / Takeaway customers' for a restaurant is:", "Cách chia 'Khách online / Khách mang đi' cho nhà hàng là:",
     MECE, MECE_VI, 0, "No overlap, but dine-in customers are missing.", "Không chồng lấn nhưng thiếu khách ăn tại chỗ."),
    ("Which split is MECE by construction?", "Cách chia nào tự nó đã MECE?",
     ["Profit = Revenue − Cost", "Young / Rich customers", "Good / Popular products", "Hanoi / Vietnam"],
     ["Lợi nhuận = Doanh thu − Chi phí", "Khách trẻ / Khách giàu", "Sản phẩm tốt / phổ biến", "Hà Nội / Việt Nam"], 0, "A formula decomposes without overlap or gap.", "Công thức phân rã không chồng lấn, không bỏ sót."),
    ("'Internal factors / External factors' is which way of building MECE?", "'Yếu tố bên trong / bên ngoài' là cách tạo MECE nào?",
     ["Formula", "Opposites", "Segments", "Brainstorm"], ["Công thức", "Từ trái nghĩa", "Phân khúc", "Brainstorm"], 1, "Antonym pairs.", "Cặp từ trái nghĩa."),
    ("Which statement about hypotheses is true?", "Phát biểu nào về giả thuyết là đúng?",
     ["They must be proven before analysis starts", "They are allowed to be wrong and are adjusted with findings", "They make the problem more complicated", "Only managers can make them"],
     ["Phải được chứng minh trước khi phân tích", "Được phép sai và điều chỉnh theo phát hiện", "Làm vấn đề phức tạp hơn", "Chỉ quản lý mới được đặt"], 1,
     "Hypotheses focus work and are meant to be tested.", "Giả thuyết giúp tập trung và là để kiểm chứng."),
])

write_quiz("ct-mece-hypothesis", 2, "Practice: break it down", "Luyện tập: chia nhỏ", [
    ("Split of customers: 'Male / Takeaway'. Verdict:", "Cách chia khách: 'Nam / Mang đi'. Đánh giá:",
     MECE, MECE_VI, 3, "Overlap (a man can order takeaway) and gaps (women dining in).", "Chồng lấn (nam có thể mua mang đi) và bỏ sót (nữ ăn tại chỗ)."),
    ("Split: 'Online / Takeaway / Dine-in / Other'. Verdict:", "Cách chia: 'Online / Mang đi / Tại chỗ / Khác'. Đánh giá:",
     MECE, MECE_VI, 2, "Distinct channels covering everything.", "Các kênh tách biệt và bao phủ toàn bộ."),
    ("Break down TikTok Shop revenue with a formula:", "Phân rã doanh thu TikTok Shop bằng công thức:",
     ["Buyers × Orders per buyer × AOV", "Buyers + Sellers + Videos", "Likes × Shares", "Revenue / Revenue"],
     ["Người mua × Số đơn mỗi người × AOV", "Người mua + Người bán + Video", "Likes × Shares", "Doanh thu / Doanh thu"], 0, "A multiplicative driver tree is MECE.", "Cây driver dạng nhân là MECE."),
    ("Usage segments '0–1, 1–3, 3–5 cups/day' have a problem:", "Phân khúc mức dùng '0–1, 1–3, 3–5 ly/ngày' có vấn đề:",
     ["Overlap at 1 and 3, and >5 is missing", "Too few segments", "Wrong units only", "No problem"],
     ["Chồng lấn ở 1 và 3, và thiếu >5", "Quá ít phân khúc", "Chỉ sai đơn vị", "Không có vấn đề"], 0, "Boundaries overlap and the range is incomplete.", "Ranh giới chồng lấn và thiếu khoảng."),
    ("Key question: 'Why did repeat rate fall?' Which is a well-formed hypothesis?", "Câu hỏi chính: 'Vì sao tỷ lệ mua lại giảm?' Đâu là giả thuyết tốt?",
     ["Things got worse", "Delivery got slower since August; check delivery time by week", "Customers are strange", "We need AI"],
     ["Mọi thứ tệ đi", "Giao hàng chậm hơn từ tháng 8; kiểm tra thời gian giao theo tuần", "Khách hàng kỳ lạ", "Cần AI"], 1,
     "Specific, testable, with the data needed.", "Cụ thể, kiểm chứng được, có dữ liệu cần thiết."),
])

write_quiz("ct-issue-tree", 1, "Issue tree rules", "Quy tắc issue tree", [
    ("Vertical logic in an issue tree means:", "Logic dọc trong issue tree nghĩa là:",
     ["Children answer the question raised by their parent", "All boxes are the same width", "Branches are sorted alphabetically", "The tree is drawn top-down"],
     ["Nút con trả lời câu hỏi nút cha đặt ra", "Các ô cùng độ rộng", "Nhánh sắp theo bảng chữ cái", "Cây vẽ từ trên xuống"], 0, "Each level answers the one above.", "Mỗi tầng trả lời tầng trên."),
    ("Items on the same level should be:", "Các mục cùng tầng nên:",
     ["Parallel, ME and CE", "As many as possible", "Mixed causes and actions", "Written by different people"],
     ["Song song, ME và CE", "Càng nhiều càng tốt", "Trộn nguyên nhân và hành động", "Do nhiều người viết"], 0, "Horizontal logic.", "Logic ngang."),
    ("Recommended number of branches per level:", "Số nhánh khuyến nghị mỗi tầng:",
     ["1", "2–5, ideally 3", "7–10", "As many as data allows"], ["1", "2–5, lý tưởng là 3", "7–10", "Bao nhiêu tùy dữ liệu"], 1,
     "Enough to be insightful, few enough to analyse.", "Đủ để có insight, đủ ít để phân tích."),
    ("Why limit the 'Other' branch?", "Vì sao hạn chế nhánh 'Other'?",
     ["It breaks ME", "It always makes CE but explains nothing", "Software cannot draw it", "It is too short"],
     ["Nó phá vỡ ME", "Nó luôn giúp đạt CE nhưng không giải thích được gì", "Phần mềm không vẽ được", "Quá ngắn"], 1, "Avoid overuse.", "Tránh lạm dụng."),
    ("'How can we increase TikTok Shop revenue?' calls for:", "'Làm sao tăng doanh thu TikTok Shop?' cần:",
     ["A diagnostic tree", "A solution tree", "A fishbone only", "A pie chart"], ["Cây chẩn đoán", "Cây giải pháp", "Chỉ xương cá", "Biểu đồ pie"], 1,
     "'How' questions → options and levers.", "Câu hỏi 'làm thế nào' → phương án và đòn bẩy."),
])

write_quiz("ct-issue-tree", 2, "Practice: review a tree", "Luyện tập: review cây", [
    ("Under 'Why did cost rise?', a child reads 'Launch a loyalty programme'. Problem:", "Dưới 'Vì sao chi phí tăng?' có nút con 'Ra mắt chương trình khách hàng thân thiết'. Vấn đề:",
     ["None", "It is an action, not a reason — breaks vertical logic", "Too long", "Should be in red"],
     ["Không có", "Đó là hành động, không phải lý do — phá vỡ logic dọc", "Quá dài", "Nên tô đỏ"], 1, "Children must answer the parent's 'why'.", "Nút con phải trả lời câu 'tại sao' của nút cha."),
    ("Customers split into seven 10-year age bands. Improvement:", "Khách được chia thành bảy nhóm tuổi cách 10 năm. Cải thiện:",
     ["Add more bands", "Use a meaningful 2–5 split, e.g. online / takeaway / dine-in", "Remove the level", "Nothing, MECE is enough"],
     ["Thêm nhóm tuổi", "Dùng cách chia 2–5 nhánh có ý nghĩa, ví dụ online / mang đi / tại chỗ", "Bỏ tầng này", "Không cần, MECE là đủ"],
     1, "MECE is necessary but not sufficient.", "MECE là cần nhưng chưa đủ."),
    ("Recruitment cost = # new employees × ? (completing the formula)", "Chi phí tuyển dụng = số nhân viên mới × ? (hoàn thành công thức)",
     ["Cost per hire", "Revenue", "Number of managers", "Office rent"], ["Chi phí mỗi lần tuyển", "Doanh thu", "Số quản lý", "Tiền thuê văn phòng"], 0, "The two drivers multiply to the total.", "Hai driver nhân lại thành tổng."),
    ("Siblings: 'Revenue', 'Cost', 'Hanoi stores'. Which rule is broken?", "Các nút anh em: 'Doanh thu', 'Chi phí', 'Cửa hàng Hà Nội'. Quy tắc nào bị vi phạm?",
     ["Parallel (same type and level)", "Vertical logic", "Zero baseline", "None"], ["Song song (cùng loại, cùng mức)", "Logic dọc", "Baseline 0", "Không có"],
     0, "A region does not belong next to financial drivers.", "Một khu vực không đứng cạnh các driver tài chính."),
    ("Typical flow when profit falls:", "Luồng thường gặp khi lợi nhuận giảm:",
     ["Solution tree first, then guess the cause", "Diagnostic tree to confirm the cause, then a solution tree for it", "Only a pie chart", "Skip structure, start coding"],
     ["Cây giải pháp trước, rồi đoán nguyên nhân", "Cây chẩn đoán để xác nhận nguyên nhân, rồi cây giải pháp cho nguyên nhân đó", "Chỉ cần biểu đồ pie", "Bỏ cấu trúc, code luôn"],
     1, "Why first, then how.", "Tại sao trước, làm thế nào sau."),
])

write_quiz("ct-prioritization", 1, "Prioritisation", "Ưu tiên", [
    ("High impact, low effort options are:", "Phương án impact cao, effort thấp là:",
     QUAD, None, 0, "Do quick wins first.", "Làm quick wins trước."),
    ("Low impact, high effort options are:", "Phương án impact thấp, effort cao là:",
     QUAD, None, 3, "Avoid money pits.", "Tránh money pits."),
    ("Which impact estimate is most useful?", "Ước lượng impact nào hữu ích nhất?",
     ["'High impact'", "'Recovers ~3% of orders ≈ 400M/month'", "'Very important'", "'Everyone wants it'"],
     ["'Impact cao'", "'Thu hồi ~3% đơn ≈ 400 triệu/tháng'", "'Rất quan trọng'", "'Ai cũng muốn'"], 1, "Quantify where possible.", "Lượng hóa khi có thể."),
    ("The main value of a weighted decision table is:", "Giá trị chính của bảng quyết định có trọng số là:",
     ["Precise decimals", "Making criteria and their importance explicit and agreed", "Making slides longer", "Avoiding decisions"],
     ["Số lẻ chính xác", "Làm rõ và thống nhất tiêu chí cùng mức quan trọng", "Làm slide dài hơn", "Tránh ra quyết định"], 1, "Transparency of criteria.", "Minh bạch tiêu chí."),
    ("'Vouchers grow orders but cut margin' describes a:", "'Voucher tăng đơn nhưng giảm biên lợi nhuận' mô tả một:",
     ["Trade-off", "Root cause", "Fallacy", "Symptom"], ["Đánh đổi", "Nguyên nhân gốc", "Ngụy biện", "Triệu chứng"], 0, "Every choice gives something up.", "Mọi lựa chọn đều hy sinh điều gì đó."),
])

write_quiz("ct-prioritization", 2, "Practice: choose and justify", "Luyện tập: chọn và giải thích", [
    ("Weights: impact 40%, cost 30%, time 20%, risk 10%. Ratings 4, 2, 5, 3. Weighted score:", "Trọng số: impact 40%, chi phí 30%, thời gian 20%, rủi ro 10%. Điểm 4, 2, 5, 3. Điểm có trọng số:",
     ["3.5", "3.4", "3.0", "14"], ["3,5", "3,4", "3,0", "14"], 0, "0.4×4 + 0.3×2 + 0.2×5 + 0.1×3 = 1.6 + 0.6 + 1.0 + 0.3 = 3.5.", "0,4×4 + 0,3×2 + 0,2×5 + 0,1×3 = 1,6 + 0,6 + 1,0 + 0,3 = 3,5."),
    ("Rebuilding the whole recommendation engine: large expected lift, 6 months of work. Quadrant:", "Xây lại toàn bộ recommendation engine: kỳ vọng tăng lớn, mất 6 tháng. Ô nào:",
     QUAD, None, 1, "High impact, high effort → big bet.", "Impact cao, effort cao → big bet."),
    ("Fixing a typo in a rarely visited help page: tiny impact, 5 minutes. Quadrant:", "Sửa lỗi chính tả ở trang trợ giúp ít người xem: impact rất nhỏ, 5 phút. Ô nào:",
     QUAD, None, 2, "Low impact, low effort → fill-in.", "Impact thấp, effort thấp → fill-in."),
    ("Options ranked by impact: 50%, 25%, 10%, 8%, 7% of total lift. With capacity for two, pick:", "Các phương án xếp theo impact: 50%, 25%, 10%, 8%, 7% tổng mức tăng. Đủ nguồn lực cho hai, chọn:",
     ["The top two (75%)", "The last two", "A random two", "None"], ["Hai cái đầu (75%)", "Hai cái cuối", "Hai cái ngẫu nhiên", "Không chọn"], 0, "80/20: the vital few.", "80/20: số ít quan trọng nhất."),
    ("Which recommendation is most credible?", "Đề xuất nào đáng tin nhất?",
     ["'Do A, it has no downside.'", "'Do A: highest score on revenue and speed; trade-off is higher cost; we'd switch to B if CAC rises above X.'", "'Do everything.'", "'The CEO prefers A.'"],
     ["'Làm A, không có nhược điểm.'", "'Làm A: điểm cao nhất về doanh thu và tốc độ; đánh đổi là chi phí cao hơn; sẽ chuyển sang B nếu CAC vượt X.'", "'Làm tất cả.'", "'CEO thích A.'"],
     1, "States criteria, trade-off and what would change the decision.", "Nêu tiêu chí, đánh đổi và điều sẽ thay đổi quyết định."),
])

write_quiz("ct-guesstimate", 1, "Guesstimates", "Guesstimate", [
    ("Starting from city population and narrowing down is:", "Bắt đầu từ dân số thành phố rồi thu hẹp dần là:",
     ["Bottom-up", "Top-down", "Pareto", "5WHY"], None, 1, "Top-down starts from a large population.", "Top-down bắt đầu từ tổng thể lớn."),
    ("Starting from one shop's daily sales × number of shops is:", "Bắt đầu từ doanh số một quán mỗi ngày × số quán là:",
     ["Bottom-up", "Top-down", "Fishbone", "PPI"], None, 0, "Bottom-up scales a unit.", "Bottom-up nhân một đơn vị lên."),
    ("Top-down gives 6M, bottom-up gives 60M. You should:", "Top-down ra 6 triệu, bottom-up ra 60 triệu. Bạn nên:",
     ["Average them", "Find the wrong assumption", "Pick the bigger one", "Report both without comment"],
     ["Lấy trung bình", "Tìm giả định sai", "Chọn số lớn hơn", "Báo cáo cả hai không bình luận"], 1, "A 10× gap signals an error.", "Lệch 10 lần là dấu hiệu có lỗi."),
    ("The first step of a guesstimate is:", "Bước đầu tiên của guesstimate là:",
     ["Calculate", "Clarify the question (units, period, scope)", "Sanity-check", "Draw a chart"],
     ["Tính toán", "Làm rõ câu hỏi (đơn vị, thời gian, phạm vi)", "Kiểm tra hợp lý", "Vẽ biểu đồ"], 1, "Clarify → structure → estimate → calculate → check.", "Làm rõ → cấu trúc → ước lượng → tính → kiểm tra."),
    ("The order of the full problem-solving process is:", "Thứ tự của toàn bộ quy trình giải quyết vấn đề là:",
     ["Analyse → Define → Structure → Prioritise → Synthesise", "Define → Structure → Prioritise → Analyse → Synthesise", "Structure → Synthesise → Define → Analyse → Prioritise", "Prioritise → Define → Analyse → Structure → Synthesise"],
     ["Phân tích → Định nghĩa → Cấu trúc → Ưu tiên → Tổng hợp", "Định nghĩa → Cấu trúc → Ưu tiên → Phân tích → Tổng hợp", "Cấu trúc → Tổng hợp → Định nghĩa → Phân tích → Ưu tiên", "Ưu tiên → Định nghĩa → Phân tích → Cấu trúc → Tổng hợp"],
     1, "Define, structure, prioritise, analyse, synthesise.", "Định nghĩa, cấu trúc, ưu tiên, phân tích, tổng hợp."),
])

write_quiz("ct-guesstimate", 2, "Practice: estimate it", "Luyện tập: ước lượng", [
    ("9.5M people × 50% coffee drinkers × 1.2 cups/day ≈", "9,5 triệu dân × 50% người uống cà phê × 1,2 ly/ngày ≈",
     ["0.57M cups/day", "5.7M cups/day", "57M cups/day", "11.4M cups/day"], ["0,57 triệu ly/ngày", "5,7 triệu ly/ngày", "57 triệu ly/ngày", "11,4 triệu ly/ngày"],
     1, "9.5 × 0.5 × 1.2 = 5.7M.", "9,5 × 0,5 × 1,2 = 5,7 triệu."),
    ("An estimate gives 30 cups per person per day for a city. This fails:", "Một ước lượng cho ra 30 ly mỗi người mỗi ngày cho một thành phố. Nó không qua được:",
     ["The per-person plausibility check", "MECE", "The F-layout", "Pareto"], ["Kiểm tra hợp lý theo đầu người", "MECE", "F-layout", "Pareto"],
     0, "Nobody drinks 30 cups a day; an assumption or a zero is wrong.", "Không ai uống 30 ly mỗi ngày; có giả định hoặc số 0 bị sai."),
    ("Bubble-tea revenue fell 15%. The best first structure:", "Doanh thu trà sữa giảm 15%. Cấu trúc đầu tiên tốt nhất:",
     ["Stores × Orders per store × AOV", "Colours × Fonts", "Staff names", "A list of competitors only"],
     ["Số cửa hàng × Số đơn mỗi cửa hàng × AOV", "Màu × Font", "Tên nhân viên", "Chỉ danh sách đối thủ"], 0, "A MECE driver formula.", "Một công thức driver MECE."),
    ("In the bubble-tea case, 'Is it vs target or vs last year? Which stores?' belongs to which step?", "Trong case trà sữa, 'So với mục tiêu hay cùng kỳ? Cửa hàng nào?' thuộc bước nào?",
     ["Define", "Structure", "Prioritise", "Synthesise"], ["Định nghĩa", "Cấu trúc", "Ưu tiên", "Tổng hợp"], 0, "Clarifying the gap and scope is defining.", "Làm rõ khoảng cách và phạm vi là định nghĩa."),
    ("A shop sells ~300 cups/day and there are ~20,000 shops and carts. Bottom-up estimate:", "Một quán bán ~300 ly/ngày và có ~20.000 quán và xe đẩy. Ước lượng bottom-up:",
     ["600K cups/day", "6M cups/day", "60M cups/day", "300K cups/day"], ["600 nghìn ly/ngày", "6 triệu ly/ngày", "60 triệu ly/ngày", "300 nghìn ly/ngày"],
     1, "300 × 20,000 = 6,000,000.", "300 × 20.000 = 6.000.000."),
])

print("ct quizzes written")
