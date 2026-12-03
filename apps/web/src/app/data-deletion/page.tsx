// apps/web/src/app/data-deletion/page.tsx
// How to ask for your data to be deleted.
"use client";

import { Contact, LegalPage, type Section } from "@/components/legal/LegalPage";
import { useI18n } from "@/lib/i18n";

const VI: Section[] = [
  { h: "Dữ liệu sẽ bị xóa", p: [
    "Tài khoản (email, tên hiển thị, mật khẩu đã mã hóa), code đã nộp và kết quả chấm, tiến độ khóa học, quiz, ghi chú, bài viết và bình luận trên mục Thảo luận, cùng dữ liệu nhận từ Google / GitHub (email và tên).",
  ] },
];

const EN: Section[] = [
  { h: "What is deleted", p: [
    "Your account (email, display name, hashed password), submitted code and results, course progress, quizzes, notes, Discuss posts and comments, and the data received from Google / GitHub (email and name).",
  ] },
];

export default function DataDeletionPage() {
  const { lang } = useI18n();
  const vi = lang === "vi";
  return (
    <LegalPage
      title={vi ? "Yêu cầu xóa dữ liệu" : "Data deletion"}
      updated={vi ? "Cập nhật: 25/11/2026" : "Updated: 25 November 2026"}
      intro={vi ? "Bạn có thể yêu cầu xóa toàn bộ dữ liệu của mình trên website bất cứ lúc nào." : "You can ask us to delete all your data on this website at any time."}
      sections={[]}
    >
      <ol className="mt-6 list-decimal space-y-2 pl-5 leading-relaxed text-stone-600">
        <li>
          {vi ? "Gửi yêu cầu tới " : "Send a request to "}
          <Contact />
          {vi ? " với tiêu đề “Xóa dữ liệu”." : " with the subject “Delete my data”."}
        </li>
        <li>{vi ? "Ghi rõ email bạn dùng để đăng nhập (hoặc tài khoản Google / GitHub đã dùng)." : "Include the email you sign in with (or the Google / GitHub account you used)."}</li>
        <li>{vi ? "Chúng tôi xác nhận và xóa dữ liệu trong vòng 30 ngày, rồi báo lại cho bạn." : "We confirm and delete the data within 30 days, then let you know."}</li>
      </ol>
      {(vi ? VI : EN).map((s) => (
        <section key={s.h} className="mt-8">
          <h2 className="text-lg font-bold text-stone-900">{s.h}</h2>
          {s.p.map((x) => (
            <p key={x} className="mt-2 leading-relaxed text-stone-600">
              {x}
            </p>
          ))}
        </section>
      ))}
    </LegalPage>
  );
}
