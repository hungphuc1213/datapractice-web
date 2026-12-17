// apps/web/src/lib/i18n-review.ts
// UI strings added by the UI/UX review of 2026-12-07 (catalog, onboarding, pricing, rankings, workspace).
// Merged into lib/i18n.tsx. VI_REVIEW must have exactly the keys of EN_REVIEW.

export const EN_REVIEW = {
  // Catalog hero (guest)
  "catalog.haveAccount": "Already have an account?",
  "catalog.signInLink": "Sign in",
  "catalog.suggestEyebrow": "Suggested for you",
  "catalog.suggestTitle": "Start with {course}",
  "catalog.redoOnboarding": "Change my goal",

  // Why LYDATA (guest, right of the hero)
  "why.title": "Why LYDATA",
  "why.data.t": "Real business datasets",
  "why.data.b": "Problems built on e-commerce, fintech and retail scenarios: the questions you get at work.",
  "why.grade.t": "Graded on hidden tests",
  "why.grade.b": "Every Submit runs on several datasets, hidden ones included, so the logic has to be right.",
  "why.path.t": "A full Data Analyst path",
  "why.path.b": "Foundations, Excel, SQL, Python, then KPIs and storytelling, with theory and quizzes per topic.",
  "why.stats": "{courses} courses · {problems} problems · {free} free topics",
  "why.learners": "{n} learners practice on LYDATA",

  // Testimonials (only rendered when lib/testimonials.ts has real entries)
  "testi.eyebrow": "Learners",
  "testi.title": "What learners say",

  // Spotlight: weekly board with fewer than 5 scorers
  "spot.invite.title": "This week's board is wide open",
  "spot.invite.body": "Only {n} learners have scored this week. Solve one problem to make the top 3.",
  "spot.invite.bodyZero": "No one has scored this week yet. Solve one problem to take first place.",
  "spot.invite.cta": "See the rankings",

  // Onboarding (first sign-in, no progress yet)
  "onb.eyebrow": "Welcome to LYDATA",
  "onb.step": "Step {n} of 3",
  "onb.goalTitle": "What is your goal?",
  "onb.goal.job": "Switch careers / get a Data Analyst job",
  "onb.goal.upskill": "Use data better in my current job",
  "onb.goal.interview": "Prepare for interviews",
  "onb.levelTitle": "Where are you now?",
  "onb.level.new": "Just starting, no SQL or Python yet",
  "onb.level.excel": "I use Excel, but not SQL yet",
  "onb.level.code": "I know basic SQL or Python",
  "onb.resultTitle": "Your first course",
  "onb.why.foundations": "Understand the analyst role, data types and the data stack before your first query. Free.",
  "onb.why.sql": "SQL is the skill most Data Analyst job posts ask for: from SELECT to window functions.",
  "onb.why.python": "You already have the basics: move on to pandas to clean and analyse bigger datasets.",
  "onb.start": "Start this course",
  "onb.skip": "Skip",
  "onb.back": "Back",
  "onb.later": "Later",

  // Pricing
  "plans.compareTitle": "Free vs Premium",
  "plans.bothInclude": "Both plans: automatic grading, unlimited Run / Submit, Rankings and Discuss.",
  "plans.includedShow": "Show the details per course",
  "plans.includedHide": "Hide the details",
  "plans.trustTitle": "Paying is simple",
  "plans.trust.qr": "Scan the VietQR code: the amount and the transfer note are filled in for you.",
  "plans.trust.account": "The bank account and its holder's name are shown at the payment step.",
  "plans.trust.activate": "Premium is switched on as soon as the center matches your transfer; you get a bell notification and an email.",
  "plans.zalo": "Ask on Zalo",

  // Rankings podium
  "rank.podium.empty": "This spot is yours",
  "rank.podium.cta": "Solve a problem",

  // Workspace
  "timer.hide": "Hide the clock (time still counts)",
  "timer.show": "Show the clock",
  "table.swipe": "Swipe to see more columns",

  // Empty states
  "empty.notesTitle": "No notes yet",
  "empty.subsTitle": "No submissions yet",
  "ui.loading": "Loading…",
} as const;

export const VI_REVIEW: Record<keyof typeof EN_REVIEW, string> = {
  "catalog.haveAccount": "Đã có tài khoản?",
  "catalog.signInLink": "Đăng nhập",
  "catalog.suggestEyebrow": "Gợi ý cho bạn",
  "catalog.suggestTitle": "Bắt đầu với {course}",
  "catalog.redoOnboarding": "Đổi mục tiêu",

  "why.title": "Vì sao chọn LYDATA",
  "why.data.t": "Dữ liệu business thực tế",
  "why.data.b": "Bài tập dựng từ bối cảnh e-commerce, fintech, bán lẻ: đúng loại câu hỏi bạn gặp khi đi làm.",
  "why.grade.t": "Chấm tự động bằng test ẩn",
  "why.grade.b": "Mỗi lần Submit chạy trên nhiều bộ dữ liệu, kể cả test ẩn, nên logic phải đúng thật.",
  "why.path.t": "Lộ trình Data Analyst trọn vẹn",
  "why.path.b": "Nền tảng, Excel, SQL, Python rồi đến KPI và storytelling, mỗi chủ đề có lý thuyết và quiz.",
  "why.stats": "{courses} khóa học · {problems} bài tập · {free} chủ đề miễn phí",
  "why.learners": "{n} học viên đang luyện tập trên LYDATA",

  "testi.eyebrow": "Học viên",
  "testi.title": "Học viên nói gì",

  "spot.invite.title": "Bảng xếp hạng tuần đang mở",
  "spot.invite.body": "Mới có {n} người ghi điểm tuần này. Giải 1 bài để vào Top 3.",
  "spot.invite.bodyZero": "Tuần này chưa ai ghi điểm. Giải 1 bài để đứng hạng nhất.",
  "spot.invite.cta": "Xem bảng xếp hạng",

  "onb.eyebrow": "Chào mừng bạn đến LYDATA",
  "onb.step": "Bước {n}/3",
  "onb.goalTitle": "Mục tiêu của bạn là gì?",
  "onb.goal.job": "Chuyển ngành / tìm việc Data Analyst",
  "onb.goal.upskill": "Dùng dữ liệu tốt hơn trong công việc hiện tại",
  "onb.goal.interview": "Ôn luyện cho vòng phỏng vấn",
  "onb.levelTitle": "Bạn đang ở mức nào?",
  "onb.level.new": "Mới bắt đầu, chưa dùng SQL hay Python",
  "onb.level.excel": "Đã dùng Excel, chưa biết SQL",
  "onb.level.code": "Đã biết SQL hoặc Python cơ bản",
  "onb.resultTitle": "Khóa nên bắt đầu",
  "onb.why.foundations": "Nắm vai trò Data Analyst, các loại dữ liệu và data stack trước khi viết query đầu tiên. Miễn phí.",
  "onb.why.sql": "SQL là kỹ năng được hỏi nhiều nhất trong JD Data Analyst: đi từ SELECT đến window function.",
  "onb.why.python": "Bạn đã có nền tảng: chuyển sang pandas để làm sạch và phân tích bộ dữ liệu lớn hơn.",
  "onb.start": "Bắt đầu khóa này",
  "onb.skip": "Bỏ qua",
  "onb.back": "Quay lại",
  "onb.later": "Để sau",

  "plans.compareTitle": "So sánh Free và Premium",
  "plans.bothInclude": "Cả hai gói: chấm tự động, Run / Submit không giới hạn, Xếp hạng và Thảo luận.",
  "plans.includedShow": "Xem chi tiết từng khóa",
  "plans.includedHide": "Thu gọn",
  "plans.trustTitle": "Thanh toán đơn giản",
  "plans.trust.qr": "Quét mã VietQR: số tiền và nội dung chuyển khoản được điền sẵn.",
  "plans.trust.account": "Số tài khoản và tên chủ tài khoản hiển thị rõ ở bước thanh toán.",
  "plans.trust.activate": "Premium được kích hoạt ngay khi trung tâm đối soát xong, bạn nhận thông báo qua chuông và email.",
  "plans.zalo": "Tư vấn Zalo",

  "rank.podium.empty": "Chỗ này dành cho bạn",
  "rank.podium.cta": "Giải một bài",

  "timer.hide": "Ẩn đồng hồ (vẫn tính giờ)",
  "timer.show": "Hiện đồng hồ",
  "table.swipe": "Vuốt ngang để xem thêm cột",

  "empty.notesTitle": "Chưa có ghi chú",
  "empty.subsTitle": "Chưa có bài nộp",
  "ui.loading": "Đang tải…",
};
