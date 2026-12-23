// apps/web/src/lib/i18n.tsx
// UI language (English / Vietnamese). Problem content (titles, statements, editorials) is translated by
// the API from the Accept-Language header (lib/api/client.ts); tables, columns and data stay English.
"use client";

import { createContext, Fragment, useCallback, useContext, useEffect, useMemo, useState } from "react";
import { EN_EXTRA, VI_EXTRA } from "./i18n-extra";
import { EN_AUDIT, VI_AUDIT } from "./i18n-audit";
import { EN_REVIEW, VI_REVIEW } from "./i18n-review";
import { EN_LEARN, VI_LEARN } from "./i18n-learning";
import { EN_COMMENTS, VI_COMMENTS } from "./i18n-comments";

import { DEFAULT_LANG, LANG_STORAGE_KEY as STORAGE_KEY, type Lang } from "./lang";
import type { FaqItem, UiOverrides } from "./sanity";

export type { Lang };
export { storedLang } from "./lang";

const EN_BASE = {
  "nav.courses": "Courses", "nav.submissions": "Submissions", "nav.rankings": "Rankings", "nav.discuss": "Discuss", "nav.store": "Pricing", "quiz.doneNext": "Quiz done. Keep going:", "quiz.nextQuiz": "Next quiz", "res.solvedNext": "All tests passed. Nice work!", "res.nextProblem": "Next problem", "res.backToList": "Back to the problem list", "out.tabResult": "Result", "out.tabTests": "Test cases", "out.noTests": "This problem has no sample test cases.", "enroll.count": "{n} learners enrolled", "enroll.enroll": "Enroll", "enroll.enrolled": "Enrolled", "enroll.leave": "Click to leave this course", "enroll.share": "Share", "enroll.copied": "Link copied", "enroll.justJoined": "just enrolled in this course", "enroll.didJoin": "enrolled in", "enroll.activity": "Learning activity", "sol.penaltyWarn": "Opening the solution before you solve it cuts this problem's ranking points by {pct}% ({full} → {after} points).", "sol.penaltyApplied": "You opened the solution before solving: this problem now gives {after} instead of {full} points.", "ws.theory": "Review theory", "ws.theoryNewTab": "Opens the lesson in a new tab; your code stays here", "ws.stuckTitle": "Stuck on this problem?", "ws.stuckBody": "Review the lesson of this topic:",
  "header.search": "Search", "header.language": "Language", "header.theme.light": "Light mode", "header.theme.dark": "Dark mode",
  "header.notifications": "Notifications", "header.signin": "Sign in",
  "user.submissions": "My submissions", "user.signout": "Sign out", "user.plan.free": "Free plan", "user.plan.premium": "Premium",
  "user.upgrade": "Upgrade to Premium",
  "notif.empty": "You're all caught up.", "notif.readAll": "Mark all as read", "notif.guest": "Sign in to get notifications about announcements and replies.",
  "search.placeholder": "Search courses, topics and problems…", "search.courses": "Courses", "search.topics": "Topics", "search.problems": "Problems",
  "search.none": "No results", "search.hint": "Type to search",
  "gate.login.title": "Sign in to start solving", "gate.login.body": "Create a free account with Google or GitHub, or sign in, to run your code and get graded. Your code stays here.",
  "gate.login.cta": "Sign in", "gate.premium.title": "This problem is part of Premium",
  "gate.premium.body": "Upgrade to Premium to unlock every topic, lesson, quiz and problem. The free topics stay free.",
  "gate.premium.cta": "See plans", "gate.later": "Maybe later",
  "login.title": "Sign in to practice", "login.subtitle": "New here? Continue with Google or GitHub to create a free account.",
  "login.google": "Continue with Google", "login.privacyNote": "We only receive your email and name.", "login.privacy": "Privacy policy", "foot.privacy": "Privacy policy", "foot.dataDeletion": "Data deletion", "login.github": "Continue with GitHub", "login.or": "or sign in with email",
  "login.email": "Email", "login.password": "Password", "login.submit": "Sign in", "login.notConfigured": "Not configured yet",
  "login.error.oauth_failed": "Sign-in with that provider failed. Please try again.", "login.error.oauth_cancelled": "Sign-in was cancelled.",
  "login.error.account_disabled": "This account is disabled.", "login.back": "Back to courses",
  "login.forgot": "Forgot password?",
  "forgot.title": "Forgot your password?", "forgot.subtitle": "Enter the email of your account and we'll send you a link to choose a new password.",
  "forgot.submit": "Send reset link", "forgot.sentTitle": "Check your inbox",
  "forgot.sentBody": "If an account exists for {email}, a reset link is on its way. It works once and expires in 30 minutes. Check your spam folder too.",
  "forgot.again": "Use another email", "forgot.backToLogin": "Back to sign in",
  "forgot.oauthHint": "Signed up with Google or GitHub? You can keep using that button, or set a password here.",
  "reset.title": "Choose a new password", "reset.subtitle": "At least 8 characters. You'll be signed out on every other device.",
  "reset.new": "New password", "reset.confirm": "Repeat new password", "reset.submit": "Save new password",
  "reset.tooShort": "The password needs at least 8 characters.", "reset.mismatch": "The two passwords don't match.",
  "reset.invalidTitle": "This link no longer works", "reset.invalidBody": "Reset links work once and expire after 30 minutes. Ask for a new one.",
  "reset.requestNew": "Send a new link", "reset.doneTitle": "Password updated", "reset.doneBody": "You can now sign in with your new password.",
  "reset.signIn": "Sign in", "reset.show": "Show", "reset.hide": "Hide",
  "courses.eyebrow": "Learn by doing", "courses.title": "Courses",
  "courses.subtitle": "Pick a course and practice with real-world style datasets. Every submission is graded automatically against hidden test cases.",
  "courses.topics": "topics", "courses.problems": "problems", "courses.solved": "solved", "courses.start": "Start learning", "courses.continue": "Continue",
  "courses.soon": "Coming soon", "courses.level": "SQL · Beginner to Advanced",
  "hub.problems": "problems", "hub.solved": "solved", "hub.match": "match", "hub.noMatch": "No problems match these filters.",
  "hub.free": "Free", "hub.premium": "Premium",
  "filter.search": "Search problems", "filter.difficulty": "Difficulty", "filter.status": "Status", "filter.clear": "Clear filters",
  "filter.all": "All", "filter.todo": "To do", "filter.attempted": "Attempted", "filter.solved": "Solved",
  "diff.easy": "Easy", "diff.medium": "Medium", "diff.hard": "Hard",
  "cal.title": "Practice calendar", "cal.guest": "Sign in to track your practice days and streak.",
  "rank.eyebrow": "Leaderboard", "rank.title": "Rankings", "rank.rule": "Earn points for every problem you solve:",
  "rank.learners": "learners", "rank.week": "This week", "rank.month": "This month", "rank.all": "All time",
  "rank.scored": "of {total} learners scored", "rank.since": "since", "rank.empty": "No one has scored in this period yet. Solve a problem to take first place!",
  "rank.rank": "Rank", "rank.learner": "Learner", "rank.solved": "Solved", "rank.points": "Points", "rank.you": "YOU",
  "rank.noPoints": "You have no points in this period yet. Solve a problem to join the board.",
  "rank.guest": "Sign in and solve problems to appear on the board.",
  "discuss.eyebrow": "Community", "discuss.title": "Discuss", "discuss.new": "New post", "discuss.search": "Search posts…",
  "discuss.all": "All", "discuss.announcement": "Announcements", "discuss.bug": "Bug reports", "discuss.idea": "Ideas", "discuss.problem": "Problem discussion",
  "discuss.empty": "No posts here yet. Start the conversation!", "discuss.instructor": "Instructor",
  "store.eyebrow": "Store", "store.title": "Choose your plan", "store.subtitle": "Start for free. Upgrade to Premium to unlock every course, topic and problem.",
  "store.free": "Free", "store.forever": "forever", "store.current": "Current plan", "store.individual": "Individual", "store.student": "Student",
  "store.month": "month", "store.months": "months", "store.perMonth": "/ month", "store.best": "Best value", "store.soon": "Coming soon",
  "store.studentNote": "Student pricing for high school and university students. A valid student ID is required when you activate the plan.",
  "store.everything": "Everything in Premium",
  "store.footnote": "Discounts are shown against the Individual 1-month price ({price}). Online checkout is not available yet. To upgrade, please contact the center.",
  "store.access.title": "What's included in each plan", "store.access.subtitle": "See which courses and topics are free and which need Premium.",
  "store.access.all": "All", "store.access.free": "Free", "store.access.premium": "Premium", "store.access.soonCourse": "Course coming soon",
  "store.access.problems": "problems",
  "sub.title": "My submissions", "sub.subtitle": "Every Run and Submit you made, newest first.",
  "sub.submits": "Submits", "sub.runs": "Runs", "sub.all": "All", "sub.total": "Submissions", "sub.accepted": "Accepted",
  "sub.rate": "Acceptance rate", "sub.solved": "Problems solved", "sub.problem": "Problem", "sub.difficulty": "Difficulty",
  "sub.result": "Result", "sub.score": "Score", "sub.runtime": "Runtime", "sub.when": "Submitted", "sub.ran": "Ran",
  "sub.empty": "Open a problem and press Submit to get graded.", "sub.browse": "Browse problems",
  "sub.more": "Load more", "sub.run": "Run", "sub.submit": "Submit",
  "menu.profile": "My profile", "menu.certificates": "Certificates", "menu.notes": "My notes", "menu.settings": "Settings",
  "profile.title": "My profile", "profile.memberSince": "Member since", "profile.solved": "Problems solved",
  "profile.points": "Total points", "profile.streak": "Day streak", "profile.topics": "Progress by topic",
  "profile.byDifficulty": "Solved by difficulty", "profile.edit": "Edit profile",
  "cert.title": "Certificates", "cert.subtitle": "Solve every problem of a topic to earn its certificate. Finish all topics to earn the course certificate.",
  "cert.locked": "Locked", "cert.earned": "Earned", "cert.view": "View certificate", "cert.print": "Print / Save as PDF",
  "cert.course": "Course certificate", "cert.close": "Close", "cert.progress": "{done} / {total} solved",
  "notes.title": "My notes", "notes.subtitle": "Notes you wrote in the Notes tab of each problem.", "notes.search": "Search notes…",
  "notes.empty": "No notes yet. Open a problem and use the Notes tab to write down what you learned.", "notes.open": "Open problem",
  "settings.title": "Settings", "settings.profile": "Profile", "settings.name": "Full name", "settings.save": "Save",
  "settings.saved": "Saved", "settings.password": "Password", "settings.current": "Current password",
  "settings.new": "New password (at least 8 characters)", "settings.change": "Change password",
  "settings.oauth": "You sign in with Google or GitHub, so this account has no password.",
  "settings.prefs": "Preferences", "settings.language": "Language", "settings.theme": "Theme", "settings.light": "Light", "settings.dark": "Dark",
  "settings.plan": "Plan", "settings.premiumUntil": "Premium until", "settings.noExpiry": "no expiry",
} as const;

const EN = { ...EN_BASE, ...EN_EXTRA, ...EN_LEARN, ...EN_AUDIT, ...EN_REVIEW, ...EN_COMMENTS };
export type Key = keyof typeof EN;

const VI_BASE: Record<keyof typeof EN_BASE, string> = {
  "nav.courses": "Khóa học", "nav.submissions": "Bài nộp", "nav.rankings": "Xếp hạng", "nav.discuss": "Thảo luận", "nav.store": "Bảng giá", "quiz.doneNext": "Bạn đã hoàn thành quiz. Tiếp tục với:", "quiz.nextQuiz": "Quiz tiếp theo", "res.solvedNext": "Bạn đã vượt qua toàn bộ test case. Làm tốt lắm!", "res.nextProblem": "Bài tiếp theo", "res.backToList": "Về danh sách bài tập", "out.tabResult": "Kết quả", "out.tabTests": "Test case", "out.noTests": "Bài này không có test case mẫu.", "enroll.count": "{n} học viên đã ghi danh", "enroll.enroll": "Ghi danh khóa học", "enroll.enrolled": "Đã ghi danh", "enroll.leave": "Bấm để hủy ghi danh", "enroll.share": "Chia sẻ", "enroll.copied": "Đã sao chép liên kết", "enroll.justJoined": "vừa ghi danh khóa học này", "enroll.didJoin": "đã ghi danh", "enroll.activity": "Hoạt động học tập", "sol.penaltyWarn": "Xem lời giải trước khi giải được bài sẽ trừ {pct}% điểm xếp hạng của bài này ({full} → {after} điểm).", "sol.penaltyApplied": "Bạn đã xem lời giải trước khi giải xong: bài này chỉ còn tính {after} thay vì {full} điểm.", "ws.theory": "Xem lại lý thuyết", "ws.theoryNewTab": "Mở bài học ở tab mới, code của bạn vẫn giữ nguyên", "ws.stuckTitle": "Bạn đang gặp khó với bài này?", "ws.stuckBody": "Xem lại phần lý thuyết của chủ đề:",
  "header.search": "Tìm kiếm", "header.language": "Ngôn ngữ", "header.theme.light": "Giao diện sáng", "header.theme.dark": "Giao diện tối",
  "header.notifications": "Thông báo", "header.signin": "Đăng nhập",
  "user.submissions": "Bài nộp của tôi", "user.signout": "Đăng xuất", "user.plan.free": "Gói miễn phí", "user.plan.premium": "Premium",
  "user.upgrade": "Nâng cấp Premium",
  "notif.empty": "Không có thông báo mới.", "notif.readAll": "Đánh dấu đã đọc tất cả", "notif.guest": "Đăng nhập để nhận thông báo và phản hồi.",
  "search.placeholder": "Tìm khóa học, chủ đề, bài tập…", "search.courses": "Khóa học", "search.topics": "Chủ đề", "search.problems": "Bài tập",
  "search.none": "Không tìm thấy kết quả", "search.hint": "Nhập từ khóa để tìm",
  "gate.login.title": "Đăng nhập để bắt đầu giải bài", "gate.login.body": "Tạo tài khoản miễn phí bằng Google, GitHub hoặc đăng nhập để chạy code và nhận kết quả chấm. Code bạn đã viết vẫn được giữ nguyên.",
  "gate.login.cta": "Đăng nhập", "gate.premium.title": "Bài này thuộc gói Premium",
  "gate.premium.body": "Nâng cấp Premium để mở khóa toàn bộ chủ đề, bài học, quiz và bài tập. Các chủ đề miễn phí vẫn luôn miễn phí.",
  "gate.premium.cta": "Xem các gói", "gate.later": "Để sau",
  "login.title": "Đăng nhập để luyện tập", "login.subtitle": "Bạn mới đến LYDATA? Tiếp tục với Google hoặc GitHub để tạo tài khoản miễn phí.",
  "login.google": "Tiếp tục với Google", "login.privacyNote": "Chúng tôi chỉ nhận email và tên của bạn.", "login.privacy": "Chính sách quyền riêng tư", "foot.privacy": "Quyền riêng tư", "foot.dataDeletion": "Xóa dữ liệu", "login.github": "Tiếp tục với GitHub", "login.or": "hoặc đăng nhập bằng email",
  "login.email": "Email", "login.password": "Mật khẩu", "login.submit": "Đăng nhập", "login.notConfigured": "Chưa khả dụng",
  "login.error.oauth_failed": "Đăng nhập qua nhà cung cấp này thất bại. Vui lòng thử lại.", "login.error.oauth_cancelled": "Bạn đã hủy đăng nhập.",
  "login.error.account_disabled": "Tài khoản này đã bị khóa.", "login.back": "Về trang khóa học",
  "login.forgot": "Quên mật khẩu?",
  "forgot.title": "Quên mật khẩu?", "forgot.subtitle": "Nhập email đã đăng ký, chúng tôi sẽ gửi liên kết để bạn đặt mật khẩu mới.",
  "forgot.submit": "Gửi liên kết đặt lại", "forgot.sentTitle": "Kiểm tra hộp thư",
  "forgot.sentBody": "Nếu email {email} đã được đăng ký, liên kết đặt lại mật khẩu đang được gửi đến. Liên kết chỉ dùng được 1 lần và hết hạn sau 30 phút. Hãy kiểm tra cả thư mục Spam.",
  "forgot.again": "Dùng email khác", "forgot.backToLogin": "Quay lại đăng nhập",
  "forgot.oauthHint": "Bạn đăng ký bằng Google hoặc GitHub? Bạn vẫn có thể đăng nhập bằng nút đó, hoặc đặt mật khẩu tại đây.",
  "reset.title": "Đặt mật khẩu mới", "reset.subtitle": "Tối thiểu 8 ký tự. Bạn sẽ được đăng xuất khỏi mọi thiết bị khác.",
  "reset.new": "Mật khẩu mới", "reset.confirm": "Nhập lại mật khẩu mới", "reset.submit": "Lưu mật khẩu mới",
  "reset.tooShort": "Mật khẩu cần tối thiểu 8 ký tự.", "reset.mismatch": "Hai mật khẩu không khớp.",
  "reset.invalidTitle": "Liên kết này không còn hiệu lực", "reset.invalidBody": "Liên kết đặt lại chỉ dùng được 1 lần và hết hạn sau 30 phút. Hãy yêu cầu liên kết mới.",
  "reset.requestNew": "Gửi liên kết mới", "reset.doneTitle": "Đã đổi mật khẩu", "reset.doneBody": "Bây giờ bạn có thể đăng nhập bằng mật khẩu mới.",
  "reset.signIn": "Đăng nhập", "reset.show": "Hiện", "reset.hide": "Ẩn",
  "courses.eyebrow": "Học qua thực hành", "courses.title": "Khóa học",
  "courses.subtitle": "Chọn khóa học và thực hành trên dataset mô phỏng nghiệp vụ thực tế. Mỗi bài nộp được chấm tự động bằng test case ẩn.",
  "courses.topics": "chủ đề", "courses.problems": "bài tập", "courses.solved": "đã giải", "courses.start": "Bắt đầu học", "courses.continue": "Học tiếp",
  "courses.soon": "Sắp ra mắt", "courses.level": "SQL · Cơ bản đến nâng cao",
  "hub.problems": "bài tập", "hub.solved": "đã giải", "hub.match": "phù hợp", "hub.noMatch": "Không có bài tập nào phù hợp với bộ lọc.",
  "hub.free": "Miễn phí", "hub.premium": "Premium",
  "filter.search": "Tìm bài tập", "filter.difficulty": "Độ khó", "filter.status": "Trạng thái", "filter.clear": "Xóa bộ lọc",
  "filter.all": "Tất cả", "filter.todo": "Chưa làm", "filter.attempted": "Đang làm", "filter.solved": "Đã giải",
  "diff.easy": "Dễ", "diff.medium": "Trung bình", "diff.hard": "Khó",
  "cal.title": "Lịch luyện tập", "cal.guest": "Đăng nhập để theo dõi số ngày luyện tập và chuỗi ngày liên tục (streak).",
  "rank.eyebrow": "Bảng xếp hạng", "rank.title": "Xếp hạng", "rank.rule": "Nhận điểm cho mỗi bài giải đúng:",
  "rank.learners": "học viên", "rank.week": "Tuần này", "rank.month": "Tháng này", "rank.all": "Toàn thời gian",
  "rank.scored": "trên {total} học viên có điểm", "rank.since": "từ", "rank.empty": "Chưa có ai ghi điểm trong giai đoạn này. Giải một bài để giành hạng nhất!",
  "rank.rank": "Hạng", "rank.learner": "Học viên", "rank.solved": "Đã giải", "rank.points": "Điểm", "rank.you": "BẠN",
  "rank.noPoints": "Bạn chưa có điểm trong giai đoạn này. Giải một bài để có tên trên bảng xếp hạng.",
  "rank.guest": "Đăng nhập và giải bài để có tên trên bảng xếp hạng.",
  "discuss.eyebrow": "Cộng đồng", "discuss.title": "Thảo luận", "discuss.new": "Bài viết mới", "discuss.search": "Tìm bài viết…",
  "discuss.all": "Tất cả", "discuss.announcement": "Thông báo", "discuss.bug": "Báo lỗi", "discuss.idea": "Ý tưởng", "discuss.problem": "Thảo luận bài tập",
  "discuss.empty": "Chưa có bài viết nào. Hãy là người mở đầu thảo luận!", "discuss.instructor": "Giảng viên",
  "store.eyebrow": "Bảng giá", "store.title": "Chọn gói học", "store.subtitle": "Bắt đầu miễn phí. Nâng cấp Premium để mở khóa mọi khóa học, chủ đề và bài tập.",
  "store.free": "Miễn phí", "store.forever": "trọn đời", "store.current": "Gói hiện tại", "store.individual": "Cá nhân", "store.student": "Học sinh, sinh viên",
  "store.month": "tháng", "store.months": "tháng", "store.perMonth": "/ tháng", "store.best": "Tiết kiệm nhất", "store.soon": "Sắp mở bán",
  "store.studentNote": "Giá dành cho học sinh, sinh viên. Cần thẻ học sinh / sinh viên hợp lệ khi kích hoạt gói.",
  "store.everything": "Quyền lợi gói Premium",
  "store.footnote": "Mức giảm được tính so với giá gói Cá nhân 1 tháng ({price}). Hiện chưa hỗ trợ thanh toán online. Để nâng cấp, vui lòng liên hệ trung tâm.",
  "store.access.title": "Nội dung trong từng gói", "store.access.subtitle": "Khóa học và chủ đề nào miễn phí, nội dung nào cần Premium.",
  "store.access.all": "Tất cả", "store.access.free": "Miễn phí", "store.access.premium": "Premium", "store.access.soonCourse": "Khóa học sắp ra mắt",
  "store.access.problems": "bài tập",
  "sub.title": "Bài nộp của tôi", "sub.subtitle": "Toàn bộ lượt Run và Submit của bạn, mới nhất ở trên cùng.",
  "sub.submits": "Submit", "sub.runs": "Run", "sub.all": "Tất cả", "sub.total": "Lượt nộp", "sub.accepted": "Đạt (AC)",
  "sub.rate": "Tỷ lệ đạt", "sub.solved": "Bài đã giải", "sub.problem": "Bài tập", "sub.difficulty": "Độ khó",
  "sub.result": "Kết quả", "sub.score": "Điểm", "sub.runtime": "Thời gian chạy", "sub.when": "Thời gian nộp", "sub.ran": "Đã chạy",
  "sub.empty": "Mở một bài tập và bấm Submit để được chấm điểm.", "sub.browse": "Xem bài tập",
  "sub.more": "Tải thêm", "sub.run": "Run", "sub.submit": "Submit",
  "menu.profile": "Hồ sơ của tôi", "menu.certificates": "Chứng chỉ", "menu.notes": "Ghi chú của tôi", "menu.settings": "Cài đặt",
  "profile.title": "Hồ sơ của tôi", "profile.memberSince": "Tham gia từ", "profile.solved": "Bài đã giải",
  "profile.points": "Tổng điểm", "profile.streak": "Chuỗi ngày liên tục", "profile.topics": "Tiến độ theo chủ đề",
  "profile.byDifficulty": "Đã giải theo độ khó", "profile.edit": "Sửa hồ sơ",
  "cert.title": "Chứng chỉ", "cert.subtitle": "Giải hết các bài của một chủ đề để nhận chứng chỉ chủ đề đó. Hoàn thành mọi chủ đề để nhận chứng chỉ khóa học.",
  "cert.locked": "Chưa đạt", "cert.earned": "Đã đạt", "cert.view": "Xem chứng chỉ", "cert.print": "In / Lưu PDF",
  "cert.course": "Chứng chỉ khóa học", "cert.close": "Đóng", "cert.progress": "{done} / {total} bài đã giải",
  "notes.title": "Ghi chú của tôi", "notes.subtitle": "Các ghi chú bạn viết trong tab Ghi chú của từng bài tập.", "notes.search": "Tìm ghi chú…",
  "notes.empty": "Mở một bài tập và dùng tab Ghi chú để lưu lại những điều bạn học được.", "notes.open": "Mở bài tập",
  "settings.title": "Cài đặt", "settings.profile": "Hồ sơ", "settings.name": "Họ và tên", "settings.save": "Lưu",
  "settings.saved": "Đã lưu", "settings.password": "Mật khẩu", "settings.current": "Mật khẩu hiện tại",
  "settings.new": "Mật khẩu mới (ít nhất 8 ký tự)", "settings.change": "Đổi mật khẩu",
  "settings.oauth": "Bạn đăng nhập bằng Google hoặc GitHub nên tài khoản này chưa có mật khẩu.",
  "settings.prefs": "Tùy chọn", "settings.language": "Ngôn ngữ", "settings.theme": "Giao diện", "settings.light": "Sáng", "settings.dark": "Tối",
  "settings.plan": "Gói", "settings.premiumUntil": "Premium đến", "settings.noExpiry": "không giới hạn",
};

const VI: Record<Key, string> = { ...VI_BASE, ...VI_EXTRA, ...VI_LEARN, ...VI_AUDIT, ...VI_REVIEW, ...VI_COMMENTS };

type Ctx = {
  lang: Lang;
  setLang: (l: Lang) => void;
  t: (k: Key, vars?: Record<string, string | number>) => string;
  /** FAQ của trang Bảng giá sửa trên Sanity; [] = dùng câu hỏi mặc định trong code. */
  faq: FaqItem[];
};
const I18nContext = createContext<Ctx>({ lang: DEFAULT_LANG, setLang: () => undefined, t: (k) => VI[k] ?? EN[k], faq: [] });

/** Chữ từ Sanity ghi đè chữ mặc định, chỉ với key có trong code (key lạ bị bỏ qua). */
function withOverrides(base: Record<Key, string>, extra: Record<string, string> | undefined): Record<Key, string> {
  if (!extra) return base;
  const out = { ...base };
  for (const [k, v] of Object.entries(extra)) if (k in base && v) out[k as Key] = v;
  return out;
}

export function I18nProvider({ children, overrides }: { children: React.ReactNode; overrides?: UiOverrides }) {
  const dict = useMemo<Record<Lang, Record<Key, string>>>(
    () => ({ en: withOverrides(EN, overrides?.en), vi: withOverrides(VI, overrides?.vi) }),
    [overrides],
  );
  const faq = overrides?.faq ?? [];
  const [lang, setLangState] = useState<Lang>(DEFAULT_LANG);
  // Bumped when the learner switches language: the page remounts, so every component fetches its
  // data again in the new language (problem titles, statements, editorials come from the API).
  const [version, setVersion] = useState(0);
  useEffect(() => {
    try {
      const saved = window.localStorage.getItem(STORAGE_KEY);
      if (saved === "vi" || saved === "en") setLangState(saved);
    } catch {
      /* storage unavailable */
    }
  }, []);
  useEffect(() => {
    document.documentElement.lang = lang;
  }, [lang]);
  const setLang = useCallback((l: Lang) => {
    try {
      window.localStorage.setItem(STORAGE_KEY, l);
    } catch {
      /* storage unavailable */
    }
    setLangState((prev) => {
      if (prev !== l) setVersion((v) => v + 1);
      return l;
    });
  }, []);
  const t = useCallback(
    (k: Key, vars?: Record<string, string | number>) => {
      let s: string = dict[lang][k] ?? dict.en[k] ?? EN[k];
      for (const [name, v] of Object.entries(vars ?? {})) s = s.replace(`{${name}}`, String(v));
      return s;
    },
    [lang, dict],
  );
  return (
    <I18nContext.Provider value={{ lang, setLang, t, faq }}>
      <Fragment key={version}>{children}</Fragment>
    </I18nContext.Provider>
  );
}

export function useI18n(): Ctx {
  return useContext(I18nContext);
}
