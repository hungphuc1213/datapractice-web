// apps/web/src/app/privacy/page.tsx
// Privacy policy, written for the Vietnamese Law on Personal Data Protection (passed 26/06/2025, in force since
// 01/01/2026): data types, purposes, controller, legal bases / consent, data subject rights (Art. 4), retention,
// deletion (Art. 14), processors and cross-border transfers (Art. 20), breach notification (Art. 23), children (Art. 24).
// Linked from the footer, the sign-up form and the Google / GitHub app settings.
"use client";

import Link from "next/link";
import { Contact, LegalPage, SecurityContact, type Section } from "@/components/legal/LegalPage";
import { BRAND } from "@/lib/format";
import { useI18n } from "@/lib/i18n";

const VI: Section[] = [
  {
    h: "1. Ai chịu trách nhiệm về dữ liệu của bạn",
    p: [
      `${BRAND} (trung tâm đào tạo Data Analytics, "chúng tôi") là bên kiểm soát và xử lý dữ liệu cá nhân của bạn trên website luyện tập này.`,
      "Chính sách này áp dụng cho mọi dữ liệu cá nhân thu thập qua website, theo Luật Bảo vệ dữ liệu cá nhân (Quốc hội thông qua ngày 26/06/2025, hiệu lực từ 01/01/2026) và các văn bản hướng dẫn.",
    ],
  },
  {
    h: "2. Dữ liệu chúng tôi thu thập",
    p: [],
    ul: [
      "Tài khoản: email, họ tên bạn nhập, tên hiển thị công khai, mật khẩu đã băm (không ai đọc được, kể cả chúng tôi), ngôn ngữ, gói Free / Premium và ngày hết hạn, thời điểm bạn đồng ý với thông báo này.",
      "Đăng nhập Google / GitHub: chỉ email và tên công khai. Chúng tôi không nhận mật khẩu, danh bạ hay bài đăng của bạn.",
      "Dữ liệu học tập: code bạn chạy / nộp, kết quả chấm, thời gian giải bài, tiến độ bài học, điểm quiz, ghi chú, bookmark, chứng chỉ.",
      "Nội dung bạn đăng: bài viết, bình luận trên Thảo luận và dưới bài học; câu hỏi gửi trợ lý AI; phần insight bạn viết.",
      "Thanh toán Premium (chuyển khoản): họ tên, email, số điện thoại, nghề nghiệp và mục tiêu học bạn điền khi đặt gói, mã đơn, số tiền, trạng thái. Chúng tôi KHÔNG nhận số thẻ, số tài khoản hay mật khẩu ngân hàng của bạn.",
      "Xác minh giá sinh viên: email trường học và mã OTP (chỉ lưu dạng băm, hết hạn sau 60 giây).",
      "Kỹ thuật: cookie phiên đăng nhập, địa chỉ IP và nhật ký truy cập ngắn hạn để chống lạm dụng và sửa lỗi.",
    ],
  },
  {
    h: "3. Mục đích xử lý",
    p: ["Chúng tôi chỉ dùng dữ liệu cho đúng các mục đích sau, mỗi mục đích tương ứng một nhóm dữ liệu:"],
    ul: [
      "Tạo và bảo vệ tài khoản, đăng nhập, đặt lại mật khẩu.",
      "Chấm bài tự động, lưu tiến độ, cấp chứng chỉ và trang xác minh chứng chỉ.",
      "Bảng xếp hạng và Thảo luận: chỉ hiển thị tên hiển thị dạng rút gọn (ví dụ \"Thảo N.\") và điểm, không hiển thị họ tên đầy đủ hay email.",
      "Trợ lý AI và nhận xét insight: gửi nội dung câu hỏi / bài làm (không kèm email, họ tên) tới nhà cung cấp AI để tạo gợi ý.",
      "Xử lý đơn Premium, đối soát chuyển khoản, cung cấp chứng từ khi bạn yêu cầu, liên hệ hỗ trợ.",
      "Gửi email cần thiết cho dịch vụ (mã xác minh, đặt lại mật khẩu, xác nhận thanh toán). Chúng tôi không gửi quảng cáo nếu bạn không đồng ý riêng.",
    ],
  },
  {
    h: "4. Căn cứ xử lý và sự đồng ý",
    p: [
      "Sau khi đăng nhập lần đầu, bạn được hỏi có đồng ý cho chúng tôi xử lý dữ liệu theo các mục đích nêu tại mục 3 hay không. Chúng tôi lưu thời điểm bạn đồng ý và phiên bản của thông báo này. Nếu không đồng ý, bạn được đăng xuất và có thể yêu cầu xóa tài khoản. Sự im lặng hoặc không phản hồi không được coi là đồng ý.",
      "Dữ liệu thanh toán được xử lý để thực hiện hợp đồng mua gói Premium và nghĩa vụ kế toán, thuế theo pháp luật.",
      "Bạn có thể rút lại sự đồng ý bất cứ lúc nào (xem mục 7). Việc rút lại không ảnh hưởng tới các hoạt động xử lý đã diễn ra trước đó.",
    ],
  },
  {
    h: "5. Chia sẻ dữ liệu và bên xử lý",
    p: [
      "Chúng tôi không bán, không cho thuê dữ liệu cá nhân và không dùng dữ liệu để quảng cáo. Dữ liệu chỉ được chia sẻ với các bên xử lý cần thiết để vận hành dịch vụ, theo hợp đồng / điều khoản bảo mật của họ:",
    ],
    ul: [
      "Máy chủ của trung tâm (Việt Nam): cơ sở dữ liệu chính, máy chấm bài.",
      "Vercel (máy chủ ngoài Việt Nam): phân phối giao diện website.",
      "Cloudflare: kết nối bảo mật giữa website và máy chủ.",
      "Google (Gemini API, Google Sheets) và Anthropic (Claude API): trợ lý AI, sổ theo dõi đơn Premium.",
      "Nhà cung cấp dịch vụ email (SMTP): gửi mã xác minh, email đặt lại mật khẩu và xác nhận thanh toán.",
      "Google / GitHub: chỉ khi bạn chọn đăng nhập bằng các dịch vụ này.",
      "Cơ quan nhà nước có thẩm quyền: khi pháp luật yêu cầu.",
    ],
  },
  {
    h: "6. Chuyển dữ liệu ra nước ngoài",
    p: [
      "Một số bên xử lý ở mục 5 đặt máy chủ ngoài Việt Nam, nên một phần dữ liệu (nội dung trang, câu hỏi gửi AI, thông tin đơn hàng trong sổ theo dõi, email) được chuyển xuyên biên giới. Chúng tôi chỉ chuyển phần dữ liệu tối thiểu cho từng mục đích, lập và cập nhật hồ sơ đánh giá tác động chuyển dữ liệu xuyên biên giới theo Điều 20 của Luật.",
    ],
  },
  {
    h: "7. Quyền của bạn",
    p: ["Theo Điều 4 của Luật, bạn có quyền:"],
    ul: [
      "Được biết về hoạt động xử lý dữ liệu của mình (chính là trang này).",
      "Đồng ý, không đồng ý hoặc rút lại sự đồng ý.",
      "Xem và tự chỉnh sửa tên, tên hiển thị, ngôn ngữ trong trang Cài đặt; yêu cầu chỉnh sửa dữ liệu khác.",
      "Yêu cầu cung cấp bản sao dữ liệu, xóa dữ liệu, hạn chế xử lý hoặc phản đối xử lý.",
      "Khiếu nại, tố cáo, khởi kiện và yêu cầu bồi thường thiệt hại theo quy định của pháp luật.",
    ],
  },
  {
    h: "8. Cách gửi yêu cầu và thời hạn phản hồi",
    p: [
      "Gửi yêu cầu bằng email đã đăng ký tới địa chỉ liên hệ ở cuối trang, ghi rõ yêu cầu (xem / sửa / xóa / rút đồng ý / hạn chế xử lý). Chúng tôi có thể đề nghị xác minh bạn là chủ tài khoản trước khi thực hiện.",
      "Chúng tôi phản hồi trong thời hạn pháp luật quy định, và cố gắng trong vòng 72 giờ làm việc. Nếu không thể thực hiện (ví dụ dữ liệu phải giữ theo nghĩa vụ kế toán), chúng tôi sẽ thông báo lý do cho bạn.",
    ],
  },
  {
    h: "9. Thời gian lưu trữ và xóa dữ liệu",
    ul: [
      "Tài khoản và dữ liệu học tập: lưu đến khi bạn xóa tài khoản, hoặc 24 tháng kể từ lần đăng nhập cuối nếu không hoạt động.",
      "Chứng từ thanh toán: lưu theo thời hạn của pháp luật kế toán, thuế (tối thiểu 10 năm), sau đó xóa.",
      "Mã OTP, liên kết đặt lại mật khẩu: tự hết hạn sau vài phút; nhật ký kỹ thuật: tối đa 90 ngày.",
      "Khi xóa tài khoản, chúng tôi xóa hoặc khử nhận dạng dữ liệu bằng biện pháp an toàn; bài viết công khai có thể được giữ dưới tên \"Người dùng đã xóa\".",
    ],
    p: [],
  },
  {
    h: "10. Bảo mật và thông báo sự cố",
    p: [
      "Mật khẩu và mã OTP chỉ lưu dạng băm, kết nối được mã hóa HTTPS, code của học viên chạy trong sandbox cách ly, quyền quản trị được giới hạn.",
      "Nếu xảy ra sự cố lộ, mất dữ liệu có thể gây tổn hại cho bạn, chúng tôi sẽ thông báo cho cơ quan chuyên trách bảo vệ dữ liệu cá nhân chậm nhất 72 giờ kể từ khi phát hiện (Điều 23) và thông báo cho người dùng bị ảnh hưởng.",
    ],
  },
  {
    h: "11. Trẻ em",
    p: [
      "Website dành cho người từ 16 tuổi trở lên. Với người dưới 16 tuổi, cha mẹ hoặc người giám hộ cần đồng ý và thay mặt thực hiện các quyền (Điều 24). Nếu phát hiện tài khoản của trẻ em chưa có sự đồng ý này, chúng tôi sẽ ngừng xử lý và xóa dữ liệu.",
    ],
  },
  {
    h: "12. Cookie",
    p: [
      "Chúng tôi chỉ dùng cookie cần thiết: một cookie phiên đăng nhập và một cookie ngắn hạn chống giả mạo khi đăng nhập Google / GitHub. Ngôn ngữ, giao diện sáng / tối và code nháp lưu trên trình duyệt của bạn. Không dùng cookie quảng cáo hay theo dõi bên thứ ba.",
    ],
  },
  {
    h: "13. Thay đổi chính sách",
    p: [
      "Khi thay đổi mục đích xử lý hoặc loại dữ liệu, chúng tôi cập nhật trang này, ghi ngày cập nhật và thông báo trên website hoặc qua email trước khi áp dụng.",
    ],
  },
];

const EN: Section[] = [
  {
    h: "1. Who is responsible for your data",
    p: [
      `${BRAND} (a Data Analytics training center, "we") controls and processes your personal data on this practice website.`,
      "This policy follows Vietnam's Law on Personal Data Protection (passed on 26 June 2025, in force since 1 January 2026) and its guiding regulations.",
    ],
  },
  {
    h: "2. Data we collect",
    p: [],
    ul: [
      "Account: email, the name you enter, a public display name, a hashed password (unreadable, even to us), language, plan (Free / Premium) and its end date, the time you accepted this notice.",
      "Google / GitHub sign-in: only your email and public name. We never receive your password, contacts or posts.",
      "Learning data: code you run / submit, grading results, solve time, lesson progress, quiz scores, notes, bookmarks, certificates.",
      "Content you post: Discuss posts and lesson comments, questions to the AI tutor, insights you write.",
      "Premium payment (bank transfer): the name, email, phone, occupation and goal you enter when ordering, order code, amount, status. We never receive your card number, bank account number or banking password.",
      "Student price check: your school email and a one-time code (stored hashed, valid for 60 seconds).",
      "Technical: a session cookie, IP address and short-lived access logs to prevent abuse and fix bugs.",
    ],
  },
  {
    h: "3. Purposes",
    p: ["We use each kind of data only for these purposes:"],
    ul: [
      "Creating and protecting your account, signing in, resetting passwords.",
      "Automatic grading, progress tracking, certificates and the certificate verification page.",
      "Rankings and Discuss: only a short display name (for example \"Thảo N.\") and points are shown, never your full name or email.",
      "AI tutor and insight feedback: the question / work (without your email or name) is sent to an AI provider to generate hints.",
      "Processing Premium orders, matching bank transfers, providing receipts on request, support.",
      "Service emails (verification codes, password resets, payment confirmations). No marketing without your separate consent.",
    ],
  },
  {
    h: "4. Legal basis and consent",
    p: [
      "After your first sign-in we ask whether you consent to the processing for the purposes in section 3. We keep the time of your consent and the version of this notice. If you do not agree, you are signed out and can ask us to delete the account. Silence or no response is never treated as consent.",
      "Payment data is processed to perform the Premium purchase and to meet accounting and tax obligations.",
      "You can withdraw consent at any time (section 7). Withdrawal does not affect processing that happened before it.",
    ],
  },
  {
    h: "5. Sharing and processors",
    p: [
      "We never sell or rent personal data and never use it for advertising. Data is shared only with the processors needed to run the service, under their contracts / privacy terms:",
    ],
    ul: [
      "The center's server (Vietnam): main database and grading machines.",
      "Vercel (servers outside Vietnam): delivers the website.",
      "Cloudflare: secure connection between the website and our server.",
      "Google (Gemini API, Google Sheets) and Anthropic (Claude API): AI tutor, Premium order log.",
      "Our email (SMTP) provider: verification codes, password reset and payment emails.",
      "Google / GitHub: only if you choose to sign in with them.",
      "Competent authorities: when the law requires it.",
    ],
  },
  {
    h: "6. Transfers outside Vietnam",
    p: [
      "Some processors in section 5 run servers outside Vietnam, so part of the data (page content, AI questions, order details in the order log, emails) is transferred abroad. We send only the minimum needed for each purpose and keep a cross-border transfer impact assessment as required by Article 20 of the Law.",
    ],
  },
  {
    h: "7. Your rights",
    p: ["Under Article 4 of the Law you may:"],
    ul: [
      "Know how your data is processed (this page).",
      "Give, refuse or withdraw consent.",
      "See and edit your name, display name and language in Settings; ask us to correct other data.",
      "Ask for a copy of your data, its deletion, restriction of processing, or object to processing.",
      "Complain, report, sue and claim damages as provided by law.",
    ],
  },
  {
    h: "8. How to make a request and response time",
    p: [
      "Email the contact address at the bottom of this page from your registered email, stating the request (access / correct / delete / withdraw consent / restrict). We may ask you to confirm you own the account first.",
      "We answer within the time required by law and aim for 72 working hours. If we cannot act (for example, records we must keep for accounting), we tell you why.",
    ],
  },
  {
    h: "9. Retention and deletion",
    p: [],
    ul: [
      "Account and learning data: until you delete your account, or 24 months after your last sign-in if inactive.",
      "Payment records: for the period required by accounting and tax law (at least 10 years), then deleted.",
      "One-time codes and reset links expire within minutes; technical logs are kept up to 90 days.",
      "When an account is deleted we erase or de-identify its data securely; public posts may remain as \"Deleted user\".",
    ],
  },
  {
    h: "10. Security and incident notification",
    p: [
      "Passwords and one-time codes are stored hashed, connections use HTTPS, learners' code runs in isolated sandboxes and admin access is restricted.",
      "If a data breach could harm you, we notify the personal data protection authority within 72 hours of discovering it (Article 23) and inform affected users.",
    ],
  },
  {
    h: "11. Children",
    p: [
      "The website is for people aged 16 and over. For anyone younger, a parent or guardian must consent and exercise the rights on their behalf (Article 24). If we find a child's account without that consent, we stop processing and delete its data.",
    ],
  },
  {
    h: "12. Cookies",
    p: [
      "Only necessary cookies: one session cookie and one short-lived anti-forgery cookie during Google / GitHub sign-in. Language, light / dark theme and draft code are kept in your browser. No advertising or third-party tracking cookies.",
    ],
  },
  {
    h: "13. Changes",
    p: [
      "If we change the purposes or the kinds of data, we update this page with a new date and announce it on the website or by email before it applies.",
    ],
  },
];

export default function PrivacyPage() {
  const { lang } = useI18n();
  const vi = lang === "vi";
  return (
    <LegalPage
      title={vi ? "Chính sách bảo vệ dữ liệu cá nhân" : "Privacy policy"}
      updated={vi ? "Cập nhật: 28/12/2026" : "Updated: 28 December 2026"}
      intro={
        vi
          ? "Trang này cho bạn biết chúng tôi thu thập dữ liệu cá nhân nào, dùng vào việc gì, chia sẻ với ai, lưu bao lâu, và cách bạn thực hiện các quyền của mình."
          : "This page explains which personal data we collect, why, who we share it with, how long we keep it, and how to exercise your rights."
      }
      sections={vi ? VI : EN}
    >
      <section className="mt-8">
        <h2 className="text-lg font-bold text-stone-900">{vi ? "14. Liên hệ" : "14. Contact"}</h2>
        <p className="mt-2 leading-relaxed text-stone-600">
          {vi ? "Yêu cầu về dữ liệu cá nhân: " : "Personal data requests: "}
          <Contact />.{" "}
          <Link href="/data-deletion" className="text-brand-700 underline">
            {vi ? "Hướng dẫn xóa dữ liệu" : "Data deletion instructions"}
          </Link>
        </p>
        <p className="mt-2 leading-relaxed text-stone-600">
          {vi ? "Báo lỗi bảo mật (riêng tư, không đăng lên Thảo luận): " : "Security reports (private, never on Discuss): "}
          <SecurityContact />.
        </p>
      </section>
    </LegalPage>
  );
}
