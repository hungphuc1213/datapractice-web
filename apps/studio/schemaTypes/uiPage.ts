// apps/studio/schemaTypes/uiPage.ts — chữ giao diện, chia theo trang và MỤC (document uiSection, ID ui-<trang>-<mục>).
// Mỗi dòng ứng với 1 key trong apps/web/src/lib/i18n*.ts. Không thêm/xóa được dòng (key phải có trong code);
// ô trống ⇒ web dùng chữ mặc định trong code. Danh sách mục: scripts/sanity/content_map.py UI_SECTIONS.
import { defineArrayMember, defineField, defineType } from "sanity";
import { placeholderError } from "./shared";

export const uiString = defineType({
  name: "uiString",
  title: "Dòng chữ",
  type: "object",
  fields: [
    defineField({ name: "key", title: "Mã (key)", type: "string", readOnly: true }),
    defineField({ name: "note", title: "Lưu ý", type: "string", readOnly: true, hidden: ({ value }) => !value }),
    defineField({ name: "placeholders", title: "Biến bắt buộc", type: "array", of: [{ type: "string" }], readOnly: true, hidden: true }),
    defineField({
      name: "vi",
      title: "Tiếng Việt",
      type: "text",
      rows: 2,
      validation: (r) =>
        r.custom((v: string | undefined, ctx) => placeholderError(v, (ctx.parent as { placeholders?: string[] })?.placeholders) ?? true),
    }),
    defineField({
      name: "en",
      title: "English",
      type: "text",
      rows: 2,
      validation: (r) =>
        r.custom((v: string | undefined, ctx) => placeholderError(v, (ctx.parent as { placeholders?: string[] })?.placeholders) ?? true),
    }),
  ],
  preview: {
    select: { vi: "vi", en: "en" },
    prepare: ({ vi, en }) => ({ title: vi || "(trống: dùng chữ mặc định)", subtitle: en ? `EN: ${en}` : undefined }),
  },
});

export const faqItem = defineType({
  name: "faqItem",
  title: "Câu hỏi thường gặp",
  type: "object",
  fields: [
    defineField({ name: "questionVi", title: "Câu hỏi (tiếng Việt)", type: "string", validation: (r) => r.required() }),
    defineField({ name: "answerVi", title: "Trả lời (tiếng Việt)", type: "text", rows: 4, validation: (r) => r.required() }),
    defineField({ name: "question", title: "Question (English)", type: "string", validation: (r) => r.required() }),
    defineField({ name: "answer", title: "Answer (English)", type: "text", rows: 4, validation: (r) => r.required() }),
  ],
  preview: { select: { title: "questionVi", subtitle: "question" } },
});

export const uiSection = defineType({
  name: "uiSection",
  title: "Chữ giao diện",
  type: "document",
  fields: [
    defineField({ name: "title", title: "Mục", type: "string", readOnly: true }),
    defineField({ name: "page", title: "Trang", type: "string", readOnly: true, hidden: true }),
    defineField({ name: "section", title: "Mã mục", type: "string", readOnly: true, hidden: true }),
    defineField({ name: "order", title: "Thứ tự", type: "number", readOnly: true, hidden: true }),
    defineField({
      name: "faq",
      title: "Câu hỏi thường gặp",
      type: "array",
      of: [defineArrayMember({ type: "faqItem" })],
      hidden: ({ document }) => document?.section !== "faq",
      description: "Thêm, xóa, kéo để đổi thứ tự. Hiện ở cuối trang Bảng giá.",
    }),
    defineField({
      name: "strings",
      title: "Các dòng chữ",
      type: "array",
      of: [defineArrayMember({ type: "uiString" })],
      // Không kéo thả, không thêm/xóa: thứ tự và số dòng do code quyết định.
      options: { sortable: false, disableActions: ["add", "addBefore", "addAfter", "duplicate", "remove", "copy"] },
      description:
        "Dòng đậm là chữ tiếng Việt đang hiện trên web, dòng mờ là bản tiếng Anh. Bấm vào để sửa. " +
        "Giữ nguyên các biến trong ngoặc nhọn như {n}. Xóa hết chữ trong ô ⇒ web dùng chữ mặc định.",
    }),
  ],
  preview: {
    select: { title: "title", strings: "strings", s0: "strings.0.vi", s1: "strings.1.vi", s2: "strings.2.vi" },
    // Dòng phụ: số dòng + vài chữ mẫu, để nhận ra mục mà không cần mở.
    prepare: ({ title, strings, s0, s1, s2 }) => {
      const samples = [s0, s1, s2].filter(Boolean).map((x: string) => `"${x.length > 30 ? `${x.slice(0, 30)}…` : x}"`);
      return { title, subtitle: `${(strings ?? []).length} dòng · vd: ${samples.join(", ")}` };
    },
  },
});
