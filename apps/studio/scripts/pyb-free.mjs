// apps/studio/scripts/pyb-free.mjs — Python Fundamentals becomes free in full (2026-12-17): pricing strings only.
// Run from apps/studio:  npx sanity exec scripts/pyb-free.mjs --with-user-token
import { getCliClient } from "sanity/cli";

const client = getCliClient({ apiVersion: "2025-01-01" });
const tx = client.transaction();
tx.patch("ui-pricing-compare", (p) =>
  p.set({
    'strings[_key=="cmp_wholeFree"].en': "Whole courses: Excel, SQL Fundamentals, Python Fundamentals, Git, Data Foundations, Critical Thinking",
    'strings[_key=="cmp_wholeFree"].vi': "Trọn khóa: Excel, SQL Fundamentals, Python Fundamentals, Git, Data Foundations, Critical Thinking",
    'strings[_key=="cmp_freeTopics"].en': "Free topics of Python for Data Analysis, Statistics, Data Visualization, KPI Metrics",
    'strings[_key=="cmp_freeTopics"].vi': "Các chủ đề miễn phí của Python for Data Analysis, Statistics, Data Visualization, KPI Metrics",
    'strings[_key=="cmp_premiumOnly"].en': "Intermediate SQL, Intermediate Python and Data Storytelling",
    'strings[_key=="cmp_premiumOnly"].vi': "Intermediate SQL, Intermediate Python và Data Storytelling",
  }),
);
tx.patch("ui-pricing-benefits", (p) =>
  p.set({
    'strings[_key=="store_f_free1"].en':
      "Excel, SQL Fundamentals, Python Fundamentals, Git, Data Foundations and Critical Thinking in full, plus the free topics of Python for Data Analysis, Statistics, Data Visualization and KPI Metrics",
    'strings[_key=="store_f_free1"].vi':
      "Trọn khóa Excel, SQL Fundamentals, Python Fundamentals, Git, Data Foundations và Critical Thinking, cùng các chủ đề miễn phí của Python for Data Analysis, Thống kê, Data Visualization và KPI Metrics",
  }),
);
tx.patch("ui-pricing-faq", (p) =>
  p.set({
    'faq[_key=="faq1"].answer':
      "Everything in the Free column above, without a time limit: whole courses (Excel, SQL Fundamentals, Python Fundamentals, Git, Data Foundations, Critical Thinking), the free topics of the other courses, auto-grading, the AI tutor (10 questions a day), Rankings and Discuss.",
    'faq[_key=="faq1"].answerVi':
      "Toàn bộ quyền lợi ở cột Free bên trên, không giới hạn thời gian: trọn khóa Excel, SQL Fundamentals, Python Fundamentals, Git, Data Foundations, Critical Thinking; các chủ đề miễn phí của những khóa khác; chấm bài tự động; trợ lý AI 10 câu hỏi mỗi ngày; Xếp hạng và Thảo luận.",
    'faq[_key=="faq2"].answer':
      "Every remaining topic, lesson, quiz and problem of every course (including Intermediate SQL, Intermediate Python and Data Storytelling), new Premium content as it is published, and 50 AI tutor questions a day.",
    'faq[_key=="faq2"].answerVi':
      "Toàn bộ chủ đề, bài học, quiz và bài tập còn lại của mọi khóa (gồm Intermediate SQL, Intermediate Python và Data Storytelling), nội dung Premium mới khi được phát hành, và trợ lý AI 50 câu hỏi mỗi ngày.",
  }),
);

const res = await tx.commit();
console.log(`OK: 3 pricing sections patched (transaction ${res.transactionId})`);
const check = await client.fetch('*[_id == "ui-pricing-compare"][0].strings[_key=="cmp_wholeFree"][0]');
console.log(JSON.stringify(check));
